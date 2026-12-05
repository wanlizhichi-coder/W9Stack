# W9Stack 架构设计说明

## 1. 借鉴 PStack 的核心思想

原版 `pstack` 之所以高效，核心不在某一条提示词技巧，而在于四点结构化工程设计：
1. **单入口路由（Mode）**：用户只需调用一个入口（`/w9-mode`），由总控根据任务类型挑选标准步骤清单（Playbook），避免每次手写长提示词遗漏关键门禁。
2. **上下文节流（Lazy Leaf Loading）**：主入口只放“触发条件 → 叶子文件指针”，详细规则、原则与剧本按需读取，不把几万字一次性塞进上下文。
3. **角色与模型解耦（Role-to-Model Config）**：把“什么工作该用什么模型和思考预算”抽成独立配置文件，而不是硬编码在几十个技能正文里。
4. **自演进闭环（Reflect & Authoring）**：每次踩坑或打磨出好流程，都能反哺回 Stack 自身。

## 2. W9Stack 相对原版 PStack 的 5 项关键演进

| 维度 | 原版 PStack | W9Stack |
| :--- | :--- | :--- |
| **宿主适配** | 强绑定 Cursor（`poteto-agent`、`~/.cursor/rules/`、Bugbot、Cloud Agent） | 面向 **T3 Code / Codex / Claude Code / Antigravity** 通用设计；配置落盘至 `~/.agents/w9stack-models.yaml` |
| **原则组织** | 24 条 `principle-*` 平铺为顶层 Skill，菜单冗长且易污染触发列表 | 收拢为 `skills/w9-mode/principles/*.md`，按需读取，不污染顶层 `/skill` 菜单 |
| **核心能力底座** | 通用软件工程与 PR 栈为主 | 以已实战验证的 `/w9-better-100x`、`/w9-multi-agent-review`、`/w9-optimize-loading`、`/w9-swarm` 为核心支柱，支持持续扩展 |
| **业务主线** | 纯软件工程 | **研发 + 科研双主线**，将科研全流程沉淀为 Stage 0–8 第一性原理唯一主干 `research-pipeline`（配套 4 份按需加载细则手册见 [`../skills/w9-mode/references/research-pipeline/`](../skills/w9-mode/references/research-pipeline/)，覆盖三大范式、全输出载体、证据边界、`verify`/`clean-replay` 与投稿返修闭环） |
| **模型治理** | 默认 Grok + Opus 固定 slug | 严格基于宿主实时可用能力（如 `orchestrator_capabilities`），内置**严禁 `fable`**、三厂商（GPT/Gemini/Claude）独立盲审；默认失败留痕上报，仅在用户显式授权容错，或用户直接显式发起独立 `/w9-multi-agent-review`（专职巡检门禁）与已获容错授权的独立 `/w9-swarm` 时执行透明故障替代（`research-pipeline` 内部联动与方案投票不自动继承换模授权，均须用户显式授权容错） |

## 3. 与原版 PStack 及其他技能的共存边界

W9Stack 的定位是**个人核心方法论底座**，而非取代所有现成工具：
- 安装器通过 `.w9stack-managed` 标记严格隔离管理范围，不会覆盖或删除 `~/.agents/skills/` 中的原版 `pstack` 或其他社区技能。
- `skills/w9-mode/references/external-skills-map.md` 明确列出了可选外部协作技能（如代码溯源 `how`/`why`、UI 审美 `impeccable`/`oil-ui`、科研绘图 `scientific-visualization` 等）；若目标机器未安装对应外部技能，Playbook 会优雅降级为内建等价步骤。
