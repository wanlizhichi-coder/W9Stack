# W9Stack

面向 **软件工程研发** 与 **科研计算/论文支持** 双主线的个人 AI Agent 工作流栈（Agent Skill Stack）。

灵感参考 [pstack](https://github.com/cursor/plugins) 的分层路由架构（`Config → Mode → Playbooks → Leaf Skills & Principles`），但从零面向 **多宿主协同**（T3 Code / Codex / Claude Code / Antigravity）与 **持续演进** 重新设计，与原版 `pstack` 及其他第三方 Skill 平行共存、互不取代。

---

## 架构总览（四层模型）

```text
L0  配置与适配层      w9-setup                → ~/.agents/w9stack-models.yaml（角色→模型池、预算、禁 fable）
L1  总控与演进层      w9-mode / w9-help / w9-evolve
L2  场景剧本层        skills/w9-mode/playbooks/*.md   （研发 + 科研双主线可执行步骤清单）
L3  原子能力与原则    skills/<domain-skill>/ + skills/w9-mode/principles/*.md（按需加载）
```

> 详细架构与与原版 PStack 的对照见 [docs/architecture.md](docs/architecture.md)；扩展新技能/剧本/原则见 [docs/extending.md](docs/extending.md)。

---

## 内置组件清单

### 1. 控制与演进技能（4 个）

| 命令 / Skill | 职责 |
| :--- | :--- |
| `/w9-mode` | W9Stack 总控模式：硬性门禁、原则按需触发、多模型编排、研发/科研 Playbook 路由 |
| `/w9-help` | 导航与选型助手：按场景推荐 Playbook、Skill 或 Principle，不越权改动文件 |
| `/w9-setup` | 交互式配置各角色模型与推理预算，写入跨宿主通用的 `~/.agents/w9stack-models.yaml` |
| `/w9-evolve` | 复盘与扩展引擎：将新工作流沉淀为标准化 Skill / Playbook / Principle 并自动校验安装 |

### 2. 领域自研技能（4 个，持续扩展）

| 命令 / Skill | 定位 |
| :--- | :--- |
| `/w9-better-100x` | 事前极致对齐：先自主尽调上下文，再分批聚焦提问（3~5 题 + 默认推荐）至 99.9% 把握，高杠杆克制交付 |
| `/w9-three-agent-review` | 过程质量门禁：原子单元拆解 + 净增量基线快照 + 3 跨厂商模型中立盲审（3/3 全票 `PASS`）+ 三轻量投票 |
| `/w9-optimize-loading` | 弱网体验闭环：Slow 3G 禁缓存 + 移动/桌面双端视口 + 修复前录屏 + `PerformanceObserver` 量化 + 根因治理与复测 |
| `/w9-autopilot` | 自动化 Bot 设计师：访谈厘清 Goal vs. Process、隐性规则与反馈闭环，在 T3 Code 落盘独立单职责项目、脚本、试跑与定时/Webhook 自动巡航 |

### 3. 双主线场景剧本（`skills/w9-mode/playbooks/`，9 套）

| 分类 | Playbook | 核心闭环 |
| :--- | :--- | :--- |
| **研发主线** | `alignment-delivery` | 需求模糊或高风险改造 → 联动 `/w9-better-100x` 对齐至 99.9% 再交付 |
| **研发主线** | `feature` | 新功能开发 → 领域建模 → 原子实现 → 真实验证 |
| **研发主线** | `bug-fix` | 缺陷治理 → 先复现 → 追根因 → 回归验证 |
| **研发主线** | `review-gate` | 高质量/长循环打磨 → 联动 `/w9-three-agent-review` 三模型盲审推进 |
| **研发主线** | `loading-cls-audit` | 加载与交互抖动治理 → 联动 `/w9-optimize-loading` 弱网双端前后录屏复测 |
| **研发主线** | `ui-polish` | 去模板化 UI/UX 精修 → 视觉方向对齐 → 渲染并实看前后截图 |
| **跨领域** | `auto-bot-design` | 重复工作自动化托管 → 联动 `/w9-autopilot` 访谈设计独立单职责 Bot 与自动巡航 |
| **科研主线** | `research-repro` | 科研计算/仿真复现 → 真实与模拟硬隔离 → 独立 `verify` 与空目录 `clean-replay` |
| **科研主线** | `paper-revision` | 期刊返修核查 → 审稿意见拆解 → 数据泄漏/方法学审查 → 合规措辞降调 |

### 4. 核心原则库（`skills/w9-mode/principles/`，首批 12 条）

原则统一收拢在 `w9-mode/principles/*.md` 中**按需加载**，避免污染顶层 `/skill` 列表与上下文描述预算：
- 需求与克制：`investigate-before-asking`、`align-to-999`、`high-leverage-restraint`
- 工程与架构：`fix-root-causes`、`model-the-domain`、`atomic-verifiable-units`
- 证据与科研：`prove-it-works`、`evidence-boundary`、`clean-replay-reproducibility`
- 协同与演进：`cross-provider-blind-review`、`guard-context-and-boundaries`、`encode-lessons-in-structure`

---

## 快速开始

### 1. 校验仓库结构与规范

```bash
python3 scripts/validate.py
```

### 2. 安装到本机统一 Skill 目录（`~/.agents/skills/`）

```bash
# 预览将同步的技能
python3 scripts/install.py --dry-run

# 实体同步安装到 ~/.agents/skills/（默认不碰非 W9Stack 技能）
python3 scripts/install.py

# 如环境配置了多机同步脚本，可在安装后一键触发同步校验
python3 scripts/install.py --sync-macs
```

### 3. 配置模型角色映射（可选，首次推荐）

在任意支持 Agent Skills 的宿主会话中运行：

```text
/w9-setup
```

### 4. 启动任务

```text
/w9-mode <描述你的目标与验收标准>
```

---

## 持续扩展 W9Stack

使用脚手架脚本快速生成新组件骨架并自动注册到 [`stack.json`](stack.json)：

```bash
# 新增独立领域 Skill
python3 scripts/new_component.py skill my-new-skill --summary "一句话描述（≤160字）"

# 新增场景 Playbook（研发或科研）
python3 scripts/new_component.py playbook perf-profiling --track engineering --summary "性能剖析闭环"

# 新增原子原则
python3 scripts/new_component.py principle zero-silent-fallback --summary "严禁静默降级或隐藏失败"
```

编写完内容后运行 `python3 scripts/validate.py && python3 scripts/install.py` 即可生效。也可以在任务结束后直接调用 `/w9-evolve` 辅助完成复盘沉淀。
