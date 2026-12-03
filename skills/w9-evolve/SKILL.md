---
name: w9-evolve
description: "W9Stack 复盘与扩展引擎：从真实任务中提炼可复用经验，规范化新增或迭代 Skill、Playbook、Principle，并自动校验与安装同步。"
disable-model-invocation: true
---

# W9Stack Evolve（复盘沉淀与持续扩展引擎）

负责让 `W9Stack` 随实际项目持续进化：把反复验证有效的工作法、踩过的坑或新打磨出的专项流程，以**最小复杂度、零冗余**的方式沉淀到 `W9Stack` 源码仓库中。

---

## 阶段一：确定进化目标与归属层级

先阅读 `W9Stack` 源码仓库（默认 `~/Development/KCKJ/W9Stack`）的 `stack.json` 与 `skills/w9-mode/SKILL.md`，避免重复造轮子，再判断本次提炼应落入哪一层：

| 归属层级 | 落点路径 | 何时选这一层 |
| :--- | :--- | :--- |
| **Principle（原子原则）** | `skills/w9-mode/principles/<slug>.md` | 跨任务通用的判断准绳或反模式红线（如“严禁静默降级”） |
| **Playbook（场景剧本）** | `skills/w9-mode/playbooks/<slug>.md` | 一类任务的端到端阶段清单与门禁组合（研发 / 科研 / 跨领域） |
| **Skill（独立能力）** | `skills/<kebab-name>/SKILL.md` | 脱离 `/w9-mode` 也会频繁单独 `/skill` 召唤的完整专项流程 |
| **现有组件修订** | 修改已有文件 | 已有 Skill/Playbook 暴露了漏洞、漂移或冗余，优先修旧而非另建新件 |

> 反膨胀门禁：仅凭一次偶发偏好不强行新增组件；优先升级既有原则/剧本，确保每个新增条目都有清晰触发边界与不可替代价值。

---

## 阶段二：与用户确认变更方案

用简明表格向用户列出拟议变更并确认（新增或结构性调整前必须确认）：
- 拟新增/修改的组件类型、名称（kebab-case）与单行描述（Skill 描述必须 `≤ 160` 字符）；
- 在 `w9-mode/SKILL.md` 中的触发路由位置（如有）；
- 是否会触及脱敏边界（禁止任何真实 IP、凭据、客户隐私或本机绝对路径 `/Users/<name>/`）。

---

## 阶段三：用脚手架生成并编写内容

1. **新增组件时优先使用脚手架**（自动保持 `stack.json` 一致）：
   ```bash
   python3 scripts/new_component.py skill <name> --summary "<≤160字描述>"
   python3 scripts/new_component.py playbook <name> --track <engineering|research|cross> --summary "<场景描述>"
   python3 scripts/new_component.py principle <name> --group <alignment|engineering|research|collaboration> --summary "<原则摘要>"
   ```
2. **高质量写作规范**：
   - 先给定位与硬性前置条件，再给分阶段可执行动作与明确验收门禁；
   - 写明**反模式（严禁做什么）**与**边界例外**；
   - 引用其他技能用相对路径指针，不整段复制粘贴造成双份漂移；
   - 所有 Skill 强制保留 `disable-model-invocation: true`。
3. 同步更新 `skills/w9-mode/SKILL.md`（若需路由）、`skills/w9-help/SKILL.md`（若是新顶层入口）以及根目录 `README.md`。

---

## 阶段四：校验、安装与同步闭环

1. 在 `W9Stack` 仓库根目录运行全量校验，必须 0 错误通过：
   ```bash
   python3 scripts/validate.py
   ```
2. 预览并实体安装到本机 `~/.agents/skills/`：
   ```bash
   python3 scripts/install.py --dry-run
   python3 scripts/install.py
   ```
3. 如用户同意跨机同步且环境配置了 `~/.agents/sync-skills.sh`，运行：
   ```bash
   python3 scripts/install.py --sync-macs
   ```
4. 汇报改动文件、`validate.py` 与 `install.py` 实测结果，以及是否需要 `git commit` / `git push`（**未获授权不自动 push**）。
