#!/usr/bin/env python3
"""Automated tests and deterministic property-based checks for W9Stack scripts & invariants."""
from __future__ import annotations

import fnmatch
import json
import random
import re
import shutil
import string
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import install  # noqa: E402
import manifest_schema  # noqa: E402
import validate  # noqa: E402


def clone_repo_to_sandbox(dst: Path) -> Path:
    shutil.copytree(
        REPO_ROOT,
        dst,
        ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", ".DS_Store"),
    )
    return dst


class TestRepositoryInvariants(unittest.TestCase):
    def test_current_repo_passes_validate(self) -> None:
        errors, counts = validate.validate_repo(REPO_ROOT)
        self.assertEqual(errors, [], f"Unexpected validation errors: {errors}")
        self.assertGreaterEqual(counts["skills"], 9)
        self.assertGreaterEqual(counts["playbooks"], 3)
        self.assertGreaterEqual(counts["principles"], 13)

    def test_rejects_top_level_principle_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            bad_dir = sb / "skills" / "principle-bad"
            bad_dir.mkdir()
            (bad_dir / "SKILL.md").write_text(
                '---\nname: principle-bad\ndescription: "bad"\ndisable-model-invocation: true\n---\n# Bad\n',
                encoding="utf-8",
            )
            data = json.loads((sb / "stack.json").read_text(encoding="utf-8"))
            data["skills"].append(
                {"name": "principle-bad", "category": "domain", "track": "cross", "summary": "bad"}
            )
            (sb / "stack.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("principle-bad" in e and "forbidden" in e for e in errors), errors)

    def test_rejects_fable_52_recommendation_and_overbroad_ban_but_allows_other_fable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            target = sb / "skills" / "w9-setup" / "SKILL.md"
            original = target.read_text(encoding="utf-8")

            # 1. Recommending claude-fable-5-2 in YAML or fable 5.2 in prose is rejected,
            #    and overly broad "任何 fable 系列" bans are also rejected.
            target.write_text(
                original.replace("<confirmed-coding-model>", "claude-fable-5-2")
                + "\n推荐使用 fable 5.2 模型进行主力开发。\n严禁任何 fable 系列模型。\n",
                encoding="utf-8",
            )
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("structured YAML/JSON block" in e for e in errors), errors)
            self.assertTrue(any("without explicit prohibition context" in e for e in errors), errors)
            self.assertTrue(any("overbroad fable ban" in e for e in errors), errors)

            # 2. Non-5.2 fable models (e.g. claude-fable-5-1) are NOT falsely rejected.
            target.write_text(
                original.replace("<confirmed-coding-model>", "claude-fable-5-1")
                + "\n允许使用 claude-fable-5-1 参与协同。\n",
                encoding="utf-8",
            )
            errors_other, _ = validate.validate_repo(sb)
            self.assertEqual(errors_other, [], f"Non-5.2 fable model was falsely rejected: {errors_other}")

    def test_rejects_cursor_lockin_in_skills_and_config_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            target = sb / "skills" / "w9-help" / "SKILL.md"
            target.write_text(
                target.read_text(encoding="utf-8") + "\nRead ~/.cursor/rules/pstack-models.mdc.\n",
                encoding="utf-8",
            )
            data = json.loads((sb / "stack.json").read_text(encoding="utf-8"))
            data["config_path"] = "~/.cursor/rules/w9stack.mdc"
            (sb / "stack.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("Cursor-specific" in e for e in errors), errors)
            self.assertTrue(any("cross-host neutrality" in e for e in errors), errors)

    def test_rejects_redaction_violations(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            leaked = sb / "skills" / "w9-help" / "SKILL.md"
            leaked.write_text(
                leaked.read_text(encoding="utf-8")
                + "\nPath: /Users/alice/secret\nHost: 100.101.102.103\nKey: sk-abcdefghijklmnopqrstuvwx\n",
                encoding="utf-8",
            )
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("Hardcoded macOS user path" in e for e in errors), errors)
            self.assertTrue(any("Tailscale or private 100.x IP" in e for e in errors), errors)
            self.assertTrue(any("Potential secret token" in e for e in errors), errors)

    def test_rejects_readme_and_help_drift(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            readme = sb / "README.md"
            readme.write_text(readme.read_text(encoding="utf-8").replace("/w9-swarm", "/w9-removed"), encoding="utf-8")
            w9help = sb / "skills" / "w9-help" / "SKILL.md"
            w9help.write_text(w9help.read_text(encoding="utf-8").replace("/w9-swarm", "/w9-removed"), encoding="utf-8")
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("README.md: missing registered skill '/w9-swarm'" in e for e in errors), errors)
            self.assertTrue(any("w9-help/SKILL.md: missing registered skill '/w9-swarm'" in e for e in errors), errors)

    def test_rejects_unknown_principle_reference_and_missing_role(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            pb = sb / "skills" / "w9-mode" / "playbooks" / "paper-pipeline.md"
            pb.write_text(
                pb.read_text(encoding="utf-8").replace("`fix-root-causes`", "`nonexistent-principle`"),
                encoding="utf-8",
            )
            setup = sb / "skills" / "w9-setup" / "SKILL.md"
            setup.write_text(
                setup.read_text(encoding="utf-8").replace("  swarm_workers:\n", "  other_role:\n"),
                encoding="utf-8",
            )
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("unknown principle 'nonexistent-principle'" in e for e in errors), errors)
            self.assertTrue(any("YAML template missing role 'swarm_workers'" in e for e in errors), errors)

    def test_rejects_symlink_inside_skills_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            (sb / "skills" / "w9-help" / "bad-link.md").symlink_to(sb / "README.md")
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("symlinks are forbidden under skills/" in e for e in errors), errors)

    def test_rejects_broken_markdown_anchor_and_accepts_valid_anchor(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            target = sb / "skills" / "w9-mode" / "SKILL.md"
            original = target.read_text(encoding="utf-8")

            # Valid heading anchor in model-routing.md passes
            target.write_text(
                original + "\n- Ref: [redlines](references/model-routing.md#2-不可违背的红线)\n",
                encoding="utf-8",
            )
            ok_errors, _ = validate.validate_repo(sb)
            self.assertEqual(ok_errors, [], f"Valid markdown anchor should pass: {ok_errors}")

            # Nonexistent heading anchor fails
            target.write_text(
                original + "\n- Broken: [bad](references/model-routing.md#nonexistent-anchor)\n",
                encoding="utf-8",
            )
            bad_errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("broken markdown anchor" in e for e in bad_errors), bad_errors)

    def test_core_safety_redlines_preserved(self) -> None:
        """Prevent accidental softening or deletion of critical multi-model safety clauses."""
        mr_text = (REPO_ROOT / "skills" / "w9-mode" / "references" / "model-routing.md").read_text(encoding="utf-8")
        self.assertIn("遵循下方全部硬红线", mr_text)
        self.assertIn("严禁未经授权静默替换模型", mr_text)

        mode_text = (REPO_ROOT / "skills" / "w9-mode" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("不自动继承换模授权", mode_text)

    def test_multi_agent_review_offers_single_and_multi_line_modes(self) -> None:
        """Ensure review skill lets the user choose single-line or multi-line (w9-swarm) execution."""
        text = (REPO_ROOT / "skills" / "w9-multi-agent-review" / "SKILL.md").read_text(encoding="utf-8")
        frontmatter = text.split("---", 2)[1]
        self.assertIn("执行模式", text)
        self.assertIn("单线（默认）", text)
        self.assertIn("多线（搭配 w9-swarm）", text)
        self.assertIn("../w9-swarm/SKILL.md", text)
        self.assertIn("每片独立", text)
        self.assertIn("主线程", text)
        self.assertIn("单线", frontmatter)
        self.assertIn("多线", frontmatter)

    def test_auto_commit_always_triggers_auto_push_without_force(self) -> None:
        """Ensure every auto-commit path automatically runs git push (without --force) and has no stale no-push rules."""
        review_text = (REPO_ROOT / "skills" / "w9-multi-agent-review" / "SKILL.md").read_text(encoding="utf-8")
        prompts_text = (REPO_ROOT / "skills" / "w9-multi-agent-review" / "references" / "prompts.md").read_text(encoding="utf-8")
        mode_text = (REPO_ROOT / "skills" / "w9-mode" / "SKILL.md").read_text(encoding="utf-8")
        swarm_text = (REPO_ROOT / "skills" / "w9-swarm" / "SKILL.md").read_text(encoding="utf-8")
        evolve_text = (REPO_ROOT / "skills" / "w9-evolve" / "SKILL.md").read_text(encoding="utf-8")
        help_text = (REPO_ROOT / "skills" / "w9-help" / "SKILL.md").read_text(encoding="utf-8")

        self.assertIn("选项 A：自动提交合并并推送", review_text)
        self.assertIn("自动执行 `git push`", review_text)
        self.assertIn("严禁 `--force` 强推", review_text)
        self.assertNotIn("默认不执行 `git push`", review_text)
        self.assertNotIn("不自动 `git push`", review_text)

        self.assertIn("已自动提交并推送", prompts_text)
        self.assertIn("自动提交即自动推送", mode_text)
        self.assertIn("同步自动 `git push`", swarm_text)
        self.assertIn("同步自动 `git push`", evolve_text)
        self.assertIn("自动提交合并并推送", help_text)

    def test_swarm_offers_pure_parallel_and_delivery_review_gate_modes(self) -> None:
        """Ensure w9-swarm lets the user choose collaboration strategy and delivery review gate."""
        text = (REPO_ROOT / "skills" / "w9-swarm" / "SKILL.md").read_text(encoding="utf-8")
        frontmatter = text.split("---", 2)[1]
        self.assertIn("协同策略", text)
        self.assertIn("自动判断（默认）", text)
        self.assertIn("分治并行", text)
        self.assertIn("同题赛马", text)
        self.assertIn("验收门禁模式", text)
        self.assertIn("纯并行（默认）", text)
        self.assertIn("交付门禁（搭配 w9-multi-agent-review）", text)
        self.assertIn("../w9-multi-agent-review/SKILL.md", text)
        self.assertIn("../w9-multi-agent-review/references/prompts.md", text)
        self.assertIn("不触发", text)
        self.assertIn("100 项", text)
        self.assertIn("全票 `PASS`", text)
        self.assertIn("返工重审 3 次", text)
        self.assertIn("分治并行", frontmatter)
        self.assertIn("同题赛马", frontmatter)
        self.assertIn("纯并行", frontmatter)
        self.assertIn("交付门禁", frontmatter)

    def test_better_100x_preserves_mode_selection_and_super_prompts(self) -> None:
        """Ensure w9-better-100x asks 普通模式 vs Super 模式 only for code tasks and keeps all 9 Super prompts verbatim."""
        text = (REPO_ROOT / "skills" / "w9-better-100x" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("普通模式", text)
        self.assertIn("Super 模式", text)
        self.assertIn("代码/软件任务", text)
        self.assertIn("非代码任务", text)
        expected_super_items = [
            "1. 软件速度提升 100 倍",
            "2. 内存占用减少 100 倍",
            "3. 存储占用减少 100 倍",
            "4. 性能提升 100 倍",
            "5. 质量提升 100 倍",
            "6. 漏洞减少 100 倍",
            "7. 隐式边界清晰度提升 100 倍",
            "8. 代码量减少 100 倍",
            "9. 用户满意度提升 100 倍",
        ]
        for item in expected_super_items:
            self.assertIn(item, text)

    def test_paper_pipeline_peer_benchmarking_invariants(self) -> None:
        """Ensure peer-anchored benchmarking is optional, non-gating, blind, and safely bounded."""
        pp_dir = REPO_ROOT / "skills" / "w9-mode"
        playbook = (pp_dir / "playbooks" / "paper-pipeline.md").read_text(encoding="utf-8")
        s14 = (pp_dir / "references" / "paper-pipeline" / "stages-discovery-to-pilot.md").read_text(encoding="utf-8")
        s58 = (pp_dir / "references" / "paper-pipeline" / "stages-evidence-to-draft.md").read_text(encoding="utf-8")
        adapters = (pp_dir / "references" / "paper-pipeline" / "domain-and-format-adapters.md").read_text(encoding="utf-8")

        self.assertIn("目标期刊同行对标与竞争力评估", playbook)
        self.assertIn("目标期刊同行对标池", s14)
        self.assertIn("peer_benchmark_pool_status", s14)
        self.assertIn("peer_benchmark_gap_notes", s58)

        for phrase in [
            "先盲审、后揭晓对标",
            "匿名混排盲审",
            "六维独立排名",
            "A/B 双向换位对决",
            "对标结果不计入盲审投票",
            "不因概率或排名偏低自动增加整改轮次",
            "仅经核实的具体缺陷触发阶段回退",
            "无合适参考论文时直接跳过，不降验收标准",
            "未公开稿件严控外发范围",
            "我们的论文在目标期刊同类论文中处于什么水平？",
            "哪些方面已经超过已发表论文？",
            "哪些方面明显落后？",
            "最可能导致拒稿的三个问题是什么？",
            "优先做哪三项改进，最有可能提高论文竞争力？",
        ]:
            self.assertIn(phrase, s58)

        self.assertIn("p-accept", adapters)
        self.assertIn("目标期刊同行对标与竞争力评估", adapters)

    def test_paper_pipeline_method_code_pruning_and_pilot_triage_invariants(self) -> None:
        """Ensure ScientistTwo-inspired upgrades keep SSOT, five-paradigm bounds, exposure locks, and defect-fix precedence."""
        pp_dir = REPO_ROOT / "skills" / "w9-mode"
        playbook = (pp_dir / "playbooks" / "paper-pipeline.md").read_text(encoding="utf-8")
        auto = (pp_dir / "references" / "paper-pipeline" / "automation-protocols.md").read_text(encoding="utf-8")
        s14 = (pp_dir / "references" / "paper-pipeline" / "stages-discovery-to-pilot.md").read_text(encoding="utf-8")
        s58 = (pp_dir / "references" / "paper-pipeline" / "stages-evidence-to-draft.md").read_text(encoding="utf-8")
        adapters = (pp_dir / "references" / "paper-pipeline" / "domain-and-format-adapters.md").read_text(encoding="utf-8")

        # P1: Method <-> Execution consistency audit (no S6 drift; Stage 5 + Stage 7 E + Stage 8 + mismatch routing)
        self.assertIn("方法/公式/操作化 ↔ Stage 5 冻结执行产物", playbook)
        self.assertIn("方法↔实现前置一致性核验", s58)
        self.assertIn("## E. 方法/公式/操作化 ↔ Stage 5 冻结执行产物一致性核验", s58)
        self.assertIn("method_execution_mismatch_count", s58)
        self.assertIn("不新增 S6", s58)
        self.assertIn("严禁为对齐旧结果倒改正文", s58)
        self.assertNotIn("scripts/verify_method_code.py", auto)

        # P2: Dual-gate pruning & unconditional defect-fix supersession (Paradigm A scoped; no rollback of leak/bug fixes)
        for phrase in [
            "合格在位者定义",
            "剪枝简化门",
            "新增复杂度 / 方法迭代门",
            "缺陷修复硬豁免",
            "无论指标升降一律无条件取代并作废旧结果",
        ]:
            self.assertIn(phrase, s14)
        self.assertIn("Stage 5 负向消融处置", s58)
        self.assertIn("方法调整的覆盖/回滚判据与缺陷修复硬豁免", s58)
        self.assertIn("严禁回滚", s58)

        # P3: Stage 4 Good / Engineer / Bad triage with hard whitelist/blacklist and anti-nesting caps
        self.assertIn("stage4_engineer_rounds", auto)
        self.assertIn("current_protocol_vK: 0/2", auto)
        self.assertIn("cumulative_charter_vJ: 0/3", auto)
        self.assertIn("global_project_total: 0/4", auto)
        for phrase in [
            "探针三档分流（`Good / Engineer / Bad`）",
            "硬白名单",
            "硬黑名单",
            "pilot_triage:",
            "Stage 4 Engineer 工程修调留痕表",
            "v<K>_r0/",
        ]:
            self.assertIn(phrase, s14)

        # Five-paradigm boundary table in domain-and-format-adapters.md
        for phrase in [
            "方法执行一致性、双门取舍与 Stage 4 `Engineer` 修调的范式边界",
            "仅继承缺陷修复豁免",
            "不适用（`N/A`）",
        ]:
            self.assertIn(phrase, adapters)

    def test_auto_invoke_skill_contract_and_product_craft_verbatim(self) -> None:
        """Ensure auto_invoke skills are strictly validated and w9-product-craft preserves all 22 rules verbatim."""
        pc_text = (REPO_ROOT / "skills" / "w9-product-craft" / "SKILL.md").read_text(encoding="utf-8")
        frontmatter = pc_text.split("---", 2)[1]
        self.assertNotIn("disable-model-invocation", frontmatter)

        expected_lines = [
            "禁止无意义的装饰性小字。",
            "禁止无意义的解释性文案。",
            "禁止在功能界面随意添加 Slogan。",
            "禁止把页面塞得太满。",
            "禁止过度卡片化、容器套容器。",
            "颜色、阴影、渐变都要有存在的理由。",
            "允许高信息密度，但必须有清晰的视觉层级。",
            "复杂度留在底层，用户界面尽可能简单。",
            "动画从哪里进、从哪里出，都要有空间连续性。",
            "动画必须可随时中断：中途再次操作时从当前态平滑响应，不跳变、不重播、不靠禁用或延时锁死输入。",
            "用户操作后必须立即获得反馈。",
            "高把握低风险操作可先乐观反馈（Optimistic UI），失败时清晰回滚并保留用户输入。",
            "顺应人的真实操作习惯留出宽容窗口（Coyote Time），可逆操作优先支持短时撤回而非事后阻断。",
            "小控件点击热区（Hitbox）须大于视觉图标，防误触漏点。",
            "用骨架屏与预加载降低感知延迟（Perceived Latency），弱网或受限时优雅降级（Graceful Degradation）保底可用。",
            "二级功能按需展开，避免一次性全部展示。",
            "日常操作保持克制，关键时刻可以有仪式感。",
            "关键完成动作可配微顿帧或轻触觉（Hitstop），强化确认感。",
            "说人话，一句话只表达一个意思。",
            "禁止 PRD 腔、工程师腔、咨询报告腔。",
            "不向普通用户解释内部架构和技术实现。",
            "能删掉 30% 的文案，就继续删。",
            "按钮、标签与导航须有清晰信息气味（Information Scent），点击前即可预判结果。",
            "用户要的是结果，后台处理尽量无感。",
            "功能可用只是基本要求。",
            "所有 Demo 尽可能使用真实产品交互。",
            "即使用户一辈子只看一次的 Onboarding，也值得打磨四五个版本。",
            "整个产品必须拥有统一的设计语言。",
            "AI 负责实现，产品判断和审美决策由人主导。",
        ]
        for line in expected_lines:
            self.assertIn(line, pc_text)

        prove_text = (REPO_ROOT / "skills" / "w9-mode" / "principles" / "prove-it-works.md").read_text(encoding="utf-8")
        self.assertIn("Vacuously True", prove_text)

        domain_text = (REPO_ROOT / "skills" / "w9-mode" / "principles" / "model-the-domain.md").read_text(encoding="utf-8")
        for term in ["Liveness", "Deadlock Freedom", "Graceful Degradation", "Linearizability"]:
            self.assertIn(term, domain_text)

        ui_pb = (REPO_ROOT / "skills" / "w9-mode" / "playbooks" / "software-uiux.md").read_text(encoding="utf-8")
        mode_skill = (REPO_ROOT / "skills" / "w9-mode" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("../../w9-product-craft/SKILL.md", ui_pb)
        self.assertIn("预设 UI/UX 技能清单", ui_pb)
        self.assertIn("../../w9-interrupt-ui/SKILL.md", ui_pb)
        self.assertIn("../../w9-motion-continuity/SKILL.md", ui_pb)
        self.assertIn("../../w9-optimize-loading/SKILL.md", ui_pb)
        self.assertIn("全套串联打磨", ui_pb)
        self.assertIn("极端数据压力态", ui_pb)
        self.assertIn("sticky hover", ui_pb)
        self.assertIn("安全区", ui_pb)
        self.assertIn("Before / After / Why", ui_pb)
        self.assertIn("「结束」", ui_pb)
        self.assertIn("../w9-product-craft/SKILL.md", mode_skill)
        self.assertIn("../w9-interrupt-ui/SKILL.md", mode_skill)
        self.assertIn("../w9-motion-continuity/SKILL.md", mode_skill)

        mc_text = (REPO_ROOT / "skills" / "w9-motion-continuity" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("disable-model-invocation: true", mc_text.split("---", 2)[1])
        for phrase in ["最多 10 条", "View Transitions API", "matchedGeometryEffect", "SharedTransitionLayout", "geometryTransition", "Reduce Motion"]:
            self.assertIn(phrase, mc_text)

        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            # 1. auto_invoke=true skill with disable-model-invocation: true is rejected
            pc_sb = sb / "skills" / "w9-product-craft" / "SKILL.md"
            pc_orig = pc_sb.read_text(encoding="utf-8")
            pc_sb.write_text(
                pc_orig.replace("\n---\n", "\ndisable-model-invocation: true\n---\n", 1),
                encoding="utf-8",
            )
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("auto_invoke=true" in e for e in errors), errors)

            # 2. Manual skill omitting disable-model-invocation is still rejected
            pc_sb.write_text(pc_orig, encoding="utf-8")
            help_sb = sb / "skills" / "w9-help" / "SKILL.md"
            help_sb.write_text(
                help_sb.read_text(encoding="utf-8").replace("disable-model-invocation: true\n", ""),
                encoding="utf-8",
            )
            errors2, _ = validate.validate_repo(sb)
            self.assertTrue(any("w9-help/SKILL.md: must set disable-model-invocation: true" in e for e in errors2), errors2)

    def test_menu_loop_playbooks_annotate_completed_rounds(self) -> None:
        """Ensure both per-round menu playbooks append parenthetical completed-round labels on finished options."""
        for slug in ("software-testing", "software-uiux"):
            pb_text = (REPO_ROOT / "skills" / "w9-mode" / "playbooks" / f"{slug}.md").read_text(encoding="utf-8")
            self.assertIn("（第 N 轮已完成）", pb_text, f"{slug}.md missing completed-round annotation format")
            self.assertIn("（第 1、3 轮已完成）", pb_text, f"{slug}.md missing multi-round merge format")
            self.assertIn("在该选项末尾用括号标注完成轮次", pb_text, f"{slug}.md missing end-of-option rule")
            self.assertIn("再次展示带已完成轮次标注的选项列表", pb_text, f"{slug}.md missing next-round redisplay rule")

    def test_autonomous_subagent_bounds_are_3_to_128(self) -> None:
        """Ensure autonomous multi-agent counts use 3-128 bounds with no stale 3-5 seat or unlimited drift."""
        targets = [
            REPO_ROOT / "stack.json",
            REPO_ROOT / "README.md",
            REPO_ROOT / "skills" / "w9-swarm" / "SKILL.md",
            REPO_ROOT / "skills" / "w9-swarm" / "references" / "dispatch-patterns.md",
            REPO_ROOT / "skills" / "w9-multi-agent-review" / "SKILL.md",
            REPO_ROOT / "skills" / "w9-multi-agent-review" / "references" / "prompts.md",
            REPO_ROOT / "skills" / "w9-better-100x" / "SKILL.md",
            REPO_ROOT / "skills" / "w9-learn" / "SKILL.md",
            REPO_ROOT / "skills" / "w9-learn" / "references" / "defense-and-perf-rubric.md",
            REPO_ROOT / "skills" / "w9-evolve" / "SKILL.md",
            REPO_ROOT / "skills" / "w9-evolve" / "references" / "session-audit.md",
            REPO_ROOT / "skills" / "w9-setup" / "SKILL.md",
            REPO_ROOT / "skills" / "w9-help" / "SKILL.md",
            REPO_ROOT / "skills" / "w9-mode" / "SKILL.md",
            REPO_ROOT / "skills" / "w9-mode" / "references" / "model-routing.md",
            REPO_ROOT / "skills" / "w9-mode" / "references" / "external-skills-map.md",
            REPO_ROOT / "skills" / "w9-mode" / "principles" / "wishful-leverage-lenses.md",
            REPO_ROOT / "skills" / "w9-mode" / "playbooks" / "paper-pipeline.md",
            REPO_ROOT / "skills" / "w9-mode" / "references" / "paper-pipeline" / "automation-protocols.md",
            REPO_ROOT / "skills" / "w9-mode" / "references" / "paper-pipeline" / "stages-discovery-to-pilot.md",
            REPO_ROOT / "skills" / "w9-mode" / "references" / "paper-pipeline" / "stages-evidence-to-draft.md",
            REPO_ROOT / "skills" / "w9-mode" / "references" / "paper-pipeline" / "domain-and-format-adapters.md",
        ]
        stale_re = re.compile(r"3[–-]5\s*(?:席|个(?:独立|跨提供方|跨厂商|并行|轻量))|不限个数|无上限并发|不设上限|不设人数上限")
        for path in targets:
            text = path.read_text(encoding="utf-8")
            self.assertIn("128", text, f"{path.relative_to(REPO_ROOT)} missing 128 upper bound")
            self.assertIsNone(
                stale_re.search(text),
                f"{path.relative_to(REPO_ROOT)} still contains stale subagent count phrase: {stale_re.findall(text)}",
            )

    def test_w9_learn_design_and_boundary_invariants(self) -> None:
        """Ensure w9-learn preserves structural invariants without coupling to brittle long Chinese sentences."""
        skill_path = REPO_ROOT / "skills" / "w9-learn" / "SKILL.md"
        rubric_path = REPO_ROOT / "skills" / "w9-learn" / "references" / "defense-and-perf-rubric.md"
        self.assertTrue(skill_path.is_file(), "w9-learn/SKILL.md must exist")
        self.assertTrue(rubric_path.is_file(), "w9-learn rubric file must exist")

        skill_text = skill_path.read_text(encoding="utf-8")
        rubric_text = rubric_path.read_text(encoding="utf-8")

        # 1. Line budget & frontmatter contract
        self.assertLessEqual(len(skill_text.splitlines()), 150, "w9-learn/SKILL.md must stay <= 150 lines")
        meta, fm_errors = validate.parse_frontmatter(skill_path, REPO_ROOT)
        self.assertEqual(fm_errors, [], fm_errors)
        self.assertEqual(meta.get("name"), "w9-learn")
        self.assertEqual(meta.get("disable-model-invocation", "").lower(), "true")

        # 2. stack.json metadata & description == summary (<= 160 chars)
        manifest, errs = manifest_schema.load_manifest_file(REPO_ROOT / "stack.json")
        self.assertEqual(errs, [])
        assert manifest is not None
        learn_entries = [s for s in manifest.skills if s.name == "w9-learn"]
        self.assertEqual(len(learn_entries), 1)
        entry = learn_entries[0]
        self.assertEqual(entry.category, "core")
        self.assertFalse(entry.auto_invoke)
        desc = meta.get("description", "")
        self.assertEqual(desc, entry.summary, "w9-learn description must match stack.json summary verbatim")
        self.assertLessEqual(len(desc), manifest_schema.MAX_SKILL_DESCRIPTION_CHARS)
        self.assertNotIn("\n", desc)

        # 3. Relative link integrity (rubric + adjacent skills + model routing)
        self.assertIn("references/defense-and-perf-rubric.md", skill_text)
        self.assertEqual(validate.check_markdown_links(skill_path, REPO_ROOT), [])
        self.assertEqual(validate.check_markdown_links(rubric_path, REPO_ROOT), [])

        # 4. Complete L0-L4 five-layer coverage
        for layer in ("L0", "L1", "L2", "L3", "L4"):
            self.assertRegex(skill_text, rf"\b{layer}\b", f"w9-learn/SKILL.md missing layer {layer}")
            self.assertRegex(rubric_text, rf"\b{layer}\b", f"defense-and-perf-rubric.md missing layer {layer}")

        # 5. Approval hard gate & L3 hook path resolution / reversibility
        self.assertRegex(skill_text, r"批准|审批")
        for combined_req in ("core.hooksPath", "git rev-parse --git-path hooks", "--no-verify"):
            self.assertIn(combined_req, skill_text, f"w9-learn/SKILL.md missing hook safety requirement: {combined_req}")
            self.assertIn(combined_req, rubric_text, f"defense-and-perf-rubric.md missing hook safety requirement: {combined_req}")

        # 6. No transcript.jsonl reading instructions; use host thread API instead
        self.assertNotIn("transcript.jsonl", skill_text, "w9-learn/SKILL.md must not instruct reading transcript.jsonl")
        self.assertNotIn("transcript.jsonl", rubric_text, "defense-and-perf-rubric.md must not instruct reading transcript.jsonl")
        self.assertIn("t3_thread_read", skill_text)
        self.assertIn("t3_thread_list", skill_text)

        # 7. No concrete user paths under skills/w9-learn/
        hardcoded_user_path_re = re.compile(r"/Users/(?!<user>|<username>)[A-Za-z0-9._-]+")
        for path in (skill_path, rubric_path):
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(
                hardcoded_user_path_re.search(text),
                f"{path.relative_to(REPO_ROOT)} contains hardcoded user path: {hardcoded_user_path_re.findall(text)}",
            )

    def test_tests_do_not_create_tempdir_in_repo_root(self) -> None:
        """Ensure test isolation: never allocate TemporaryDirectory directly inside REPO_ROOT."""
        forbidden = re.compile(r"TemporaryDirectory\([^)]*dir\s*=\s*REPO_ROOT")
        for test_file in sorted((REPO_ROOT / "tests").glob("*.py")):
            text = test_file.read_text(encoding="utf-8")
            # Strip comments/strings check only on actual calls (exclude this regex literal line itself)
            for lineno, line in enumerate(text.splitlines(), 1):
                if "forbidden = re.compile" in line:
                    continue
                self.assertIsNone(
                    forbidden.search(line),
                    f"{test_file.name}:{lineno} must not create TemporaryDirectory inside REPO_ROOT",
                )

    def test_property_manifest_schema_fuzz_invariants(self) -> None:
        """Deterministic property-based checks on kebab-case, description bounds, and schema enums."""
        rng = random.Random(20261205)
        base_raw = json.loads((REPO_ROOT / "stack.json").read_text(encoding="utf-8"))

        # 1. Valid generated kebab-case names & <=160 single-line summaries always parse cleanly
        for _ in range(40):
            raw = json.loads(json.dumps(base_raw))
            parts = [
                "".join(rng.choices(string.ascii_lowercase + string.digits, k=rng.randint(2, 5)))
                for _ in range(rng.randint(1, 3))
            ]
            name = "w9-" + "-".join(parts)
            summary = "a" * rng.randint(1, manifest_schema.MAX_SKILL_DESCRIPTION_CHARS)
            raw["skills"].append(
                {
                    "name": name,
                    "category": rng.choice(manifest_schema.ALLOWED_SKILL_CATEGORIES),
                    "track": rng.choice(manifest_schema.ALLOWED_TRACKS),
                    "summary": summary,
                }
            )
            _, errs = manifest_schema.parse_manifest_data(raw)
            self.assertEqual(errs, [], f"Valid generated skill {name} failed: {errs}")

        # 2. Descriptions >160 chars or multiline always fail
        for _ in range(25):
            raw = json.loads(json.dumps(base_raw))
            over = "x" * rng.randint(manifest_schema.MAX_SKILL_DESCRIPTION_CHARS + 1, 220)
            raw["skills"][0]["summary"] = over
            _, errs = manifest_schema.parse_manifest_data(raw)
            self.assertTrue(any("exceeds 160 chars" in e for e in errs), errs)

            raw2 = json.loads(json.dumps(base_raw))
            raw2["skills"][0]["summary"] = "line1\nline2"
            _, errs2 = manifest_schema.parse_manifest_data(raw2)
            self.assertTrue(any("single-line" in e for e in errs2), errs2)


class TestInstallAndScaffoldScripts(unittest.TestCase):
    def test_install_preserves_third_party_skills_and_uses_real_copies(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            third_party = target / "poteto-mode"
            third_party.mkdir(parents=True)
            (third_party / "SKILL.md").write_text("# external\n", encoding="utf-8")

            retired = target / "w9-retired-skill"
            retired.mkdir(parents=True)
            (retired / ".w9stack-managed").write_text('{"stack":"W9Stack"}\n', encoding="utf-8")

            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "install.py"), "--target", str(target)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            self.assertTrue((third_party / "SKILL.md").exists(), "Must not touch non-W9Stack skill")
            self.assertFalse(retired.exists(), "Must prune retired managed skill")

            manifest, _ = manifest_schema.load_manifest_file(REPO_ROOT / "stack.json")
            assert manifest is not None
            self.assertIn(".DS_Store", install.INSTALL_IGNORE_PATTERNS)
            self.assertIn("__pycache__", install.INSTALL_IGNORE_PATTERNS)

            def collect_tree_bytes(root: Path, ignore_marker: bool) -> dict[str, bytes]:
                files: dict[str, bytes] = {}
                for path in sorted(root.rglob("*")):
                    rel = path.relative_to(root)
                    if any(
                        any(fnmatch.fnmatch(part, pat) for pat in install.INSTALL_IGNORE_PATTERNS)
                        for part in rel.parts
                    ):
                        continue
                    if ignore_marker and rel.as_posix() == install.MARKER_FILE:
                        continue
                    if path.is_file():
                        files[rel.as_posix()] = path.read_bytes()
                return files

            for skill in manifest.skills:
                installed = target / skill.name
                self.assertTrue(installed.is_dir())
                self.assertFalse(installed.is_symlink(), f"{skill.name} must be a real copy, not symlink")
                self.assertTrue((installed / install.MARKER_FILE).is_file())
                src_files = collect_tree_bytes(REPO_ROOT / "skills" / skill.name, ignore_marker=False)
                dst_files = collect_tree_bytes(installed, ignore_marker=True)
                self.assertEqual(dst_files, src_files, f"Installed copy of {skill.name} diverged from source")

            # Verify every registered playbook and principle is synced under installed w9-mode
            for pb in manifest.playbooks:
                self.assertTrue((target / "w9-mode" / "playbooks" / f"{pb.slug}.md").is_file())
            for pr in manifest.principles:
                self.assertTrue((target / "w9-mode" / "principles" / f"{pr.slug}.md").is_file())

            # Uninstall only removes managed skills
            proc_un = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "install.py"), "--target", str(target), "--uninstall"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc_un.returncode, 0, proc_un.stdout + proc_un.stderr)
            self.assertTrue((third_party / "SKILL.md").exists())
            self.assertFalse((target / "w9-mode").exists())

    def test_new_component_cli_rejects_invalid_inputs_in_sandbox(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            script = sb / "scripts" / "new_component.py"

            bad_prefix = subprocess.run(
                [sys.executable, str(script), "skill", "principle-x", "--summary", "bad"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(bad_prefix.returncode, 0)

            bad_link = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "playbook",
                    "new-pb",
                    "--summary",
                    "test",
                    "--linked-skill",
                    "does-not-exist",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(bad_link.returncode, 0)

            good = subprocess.run(
                [sys.executable, str(script), "skill", "w9-demo-check", "--summary", "演示技能摘要"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
            self.assertTrue((sb / "skills" / "w9-demo-check" / "SKILL.md").exists())


if __name__ == "__main__":
    unittest.main()
