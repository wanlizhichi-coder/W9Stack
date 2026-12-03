# Playbook: 三方盲审渐进式门禁迭代（Review Gate）

- **主线**：研发 / 跨领域通用
- **适用场景**：需要高可信逐项推进、防主观盲区、连续多轮精细打磨，或用户明确要求三模型一致通过门禁。
- **直接联动**：[`../../w9-three-agent-review/SKILL.md`](../../w9-three-agent-review/SKILL.md) 及 [`../../w9-three-agent-review/references/prompts.md`](../../w9-three-agent-review/references/prompts.md)
- **必读原则**：`atomic-verifiable-units`、`cross-provider-blind-review`、`prove-it-works`

## 执行步骤

1. **启动前硬前置**：
   - 明确目标范围、停止条件（未指明时按 `w9-three-agent-review` 默认规则执行），并区分“必做单元”与“巡检/优化单元”；
   - 必须通过原生弹窗让用户二选一提交策略（自动提交合并 vs 最后经人工审查后再提交）；
   - 调用一次 `orchestrator_capabilities` 核实可用跨厂商模型（严格排除 `fable`），并记录启动前 `git status` 与分支基准。
2. **原子单元与精确基线快照**：每轮只做 1 项原子改动（或同一关注点 2~3 项极小改动），改前生成净增量基线快照（涉及 UI 时先截 Before 图）存于仓库外 `/tmp/w9-three-agent-review/round-<N>/`。
3. **实施自检并冻结工作区**：落地改动、运行验证、导出净增量 `change.diff`（UI 任务截同条件 After 图），随后立即冻结工作区直至本轮评审结束。
4. **并行三跨厂商中立盲审**：用独立新 `delegate_task` 并行派发 GPT / Gemini / Claude 三个只读评审员（禁 `fable`、禁诱导、带超时与替代接力保护）；互斥方案用三轻量模型投票定案。
5. **门禁裁决与收尾**：
   - 3/3 `PASS` 按启动策略自动 commit 或保留工作区并推进下一轮；
   - 任一 `FAIL`：必做单元限次返工并用全新评审线程重审（超限则精确回滚并标阻塞），巡检单元直接回滚跳过；
   - 达到停止条件后输出完整汇总表，严格按选定提交模式收尾（未经明确要求不 `git push`）。
