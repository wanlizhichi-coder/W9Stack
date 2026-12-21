---
name: w9-setup
description: "交互式配置 W9Stack 各角色模型池与推理预算，严格排除 fable 5.2，生成跨宿主通用的 ~/.agents/w9stack-models.yaml。"
disable-model-invocation: true
---

# Setup W9Stack（多宿主模型与预算配置）

为 `W9Stack` 生成或更新跨宿主通用的角色模型配置文件 `~/.agents/w9stack-models.yaml`，供 `/w9-mode`、`/w9-multi-agent-review` 及后续扩展技能统一读取，彻底解耦宿主差异（适配 T3 Code / Codex / Claude Code / Antigravity）。

---

## 执行步骤

### 1. 探测当前宿主实时可用模型

1. 若当前环境存在 `orchestrator_capabilities` 工具，**必须先调用一次**获取实时可用的提供方实例、模型 ID 与合法参数（如 `reasoningEffort` / `thought_level` / `effort` / `fastMode` / `serviceTier`）。
2. 若当前宿主无能力查询工具，列出当前会话明确可用的模型列表；实在无法探测时请用户确认可用模型 ID。
3. **强制过滤红线**：遵循 [`../w9-mode/references/model-routing.md`](../w9-mode/references/model-routing.md)，从候选池中**剔除 `fable 5.2`（`claude-fable-5-2`）**，严禁将其写入任何席位或替补池（其余非 `fable 5.2` 模型不受此限）。

### 2. 读取现有配置（如存在）

检查 `~/.agents/w9stack-models.yaml` 是否存在：
- 若存在，读取当前 `budget` 与各角色配置作为默认值展示，保留用户先前自定义的有效模型。
- 若不存在，使用 [`../w9-mode/references/model-routing.md`](../w9-mode/references/model-routing.md) 中的默认角色结构，并仅保留第 1 步探测确认存在的真实模型 ID。

### 3. 交互确认预算与角色映射

优先使用宿主原生交互提问工具（如 `ask_question` / `AskUserQuestion`），分最多 2 步完成确认：

1. **选择默认推理预算档位**：
   - `high`（推荐）：复杂开发、科研核验与多子代理盲审用高推理档，轻量投票用低推理档；
   - `max`：关键架构、困难并发或核心科研证明追求上限推理；
   - `balanced`：常规开发用中等推理档，仅核心盲审与难题升档；
   - `economy`：控制 token 消耗，更多角色走轻量模型或 `inherit-non-fable-5-2`。
2. **确认角色映射表**（向用户展示预览表格后再确认是否微调）：
   - `swarm_workers`：`/w9-swarm` 与 `/w9-better-100x` 按复杂度自主调度的 3–128 个（至少 3 个、最多 128 个）并发子代理（按切片分级 `low`/`high`/`max`）；
   - `primary_coding`：常规功能开发、重构与脚本实现；
   - `hardest_tasks`：跨模块架构设计、棘手并发、科研方法学核查与根因攻坚；
   - `research_verify`：科研计算复现核对、统计/不等式验证与证据审计；
   - `review_panel`：多子代理独立盲审 3–128 席位池（至少 3 席、最多 128 席，自主判断；核心 3 席必覆盖 GPT / Gemini / Claude，按需扩展第 4–128 席互补型号或独立视角）；
   - `vote_panel`：互斥方案轻量模型投票 3–128 席位池（至少 3 席、最多 128 席，自主判断；跨提供方、低延迟，优先奇数席）；
   - `fallback_order`：容错替代优先级（默认 `[gemini, claude, gpt]`，且不与其余席位重复）。

> 校验要求：写入配置的所有模型 ID 必须是第 1 步探测确认可用的合规模型（排除 `fable 5.2`，或使用占位别名 `inherit-non-fable-5-2`）。

### 4. 原子写入 `~/.agents/w9stack-models.yaml`

以清晰、幂等的 YAML 结构整文件写入 `~/.agents/w9stack-models.yaml`（示例骨架）：

```yaml
# W9Stack 跨宿主角色模型配置（由 /w9-setup 生成与更新）
# 约束：严禁写入 fable 5.2（claude-fable-5-2）；多模型评审席位须跨提供方
schema_version: 1
updated_at: "YYYY-MM-DD"
budget: high

policies:
  ban_patterns:
    - "claude-fable-5-2"
    - "fable 5.2"
  silent_fallback: false
  fallback_provider_order:
    - gemini
    - claude
    - gpt

roles:
  swarm_workers:
    model: "<confirmed-worker-model>"
    options: {}
  primary_coding:
    model: "<confirmed-coding-model>"
    options: {}
  hardest_tasks:
    model: "<confirmed-strong-model>"
    options: {}
  research_verify:
    model: "<confirmed-reasoning-model>"
    options: {}
  review_panel:
    - provider: codex
      model: "<confirmed-gpt-model>"
      options: {}
    - provider: antigravity
      model: "<confirmed-gemini-model>"
      options: {}
    - provider: claude
      model: "<confirmed-claude-model>"
      options: {}
  vote_panel:
    - provider: antigravity
      model: "<confirmed-gemini-light-model>"
      options: {}
    - provider: claude
      model: "<confirmed-claude-light-model>"
      options: {}
    - provider: codex
      model: "<confirmed-gpt-light-model>"
      options: {}
```

### 5. 校验与生效说明

1. 回读 `~/.agents/w9stack-models.yaml`，核验无 `fable 5.2`（`claude-fable-5-2`）模型配置、无真实 API Key 或敏感凭据。
2. 告知用户配置已落盘路径及各角色最终映射；如需同步至其他 Mac，提示该文件独立于公开 Git 仓库，可按需复制或随本地同步策略管理。
