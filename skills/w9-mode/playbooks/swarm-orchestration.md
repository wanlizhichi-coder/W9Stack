# Playbook: 弹性多子代理并发协同（Swarm Orchestration）

- **主线**：研发 / 科研计算与多维度复杂任务（跨领域通用）
- **适用场景**：任务跨多个模块、需要大范围并行尽调、多路互不干扰的代码/测试实施、多方案探索竞赛，或任何通过主线程按复杂度动态调度不限个数子代理可显著提效的场景。
- **直接联动**：[`../../w9-swarm/SKILL.md`](../../w9-swarm/SKILL.md) 及 [`../../w9-swarm/references/dispatch-patterns.md`](../../w9-swarm/references/dispatch-patterns.md)
- **必读原则**：`investigate-before-asking`、`model-the-domain`、`guard-context-and-boundaries`、`cross-provider-blind-review`、`prove-it-works`

## 执行步骤

1. **启动弹窗与极速尽调**：派发子代理或改动文件前，先通过原生弹窗一次让用户选定两项——**协同策略**（自动判断·默认 / 分治并行处理不同切片 / 同题赛马多模型独立求解择优，代码修改强制独立 `worktree`）与**验收门禁模式**（纯并行·默认 / 交付门禁·搭配 [`w9-multi-agent-review`](../../w9-multi-agent-review/SKILL.md)）；选交付门禁时先读取 `../../w9-multi-agent-review/SKILL.md` 并记录任务级 Git 基线快照与 `/tmp/w9-swarm-review/<task-slug>/` 证据目录。随后主线程只读摸清仓库骨架、任务依赖图（DAG）与验证方式，按复杂度档位（L0 极简直出不强行拆代理；L1~L3 按独立切片数或赛马路数弹性决定 1 到不限个数子代理与波次）定策略。
2. **核实实时合规模型池**：读取 `~/.agents/w9stack-models.yaml`（如存在），并在 T3 Code 环境下调用一次 `orchestrator_capabilities` 核实可用模型与参数；严格遵循 [`../references/model-routing.md`](../references/model-routing.md)（禁用 `fable 5.2`）。
3. **冻结共享契约与写隔离设计**：只读子代理可无上限共享并发；写入型子代理必须先由主线程冻结共享接口契约，并强制落实「互不相交的路径白名单」或「独立 worktree（`isolation: "worktree"`）隔离」，杜绝并发写冲突。
4. **整波次批量派发自足简报**：套用 [`../../w9-swarm/references/dispatch-patterns.md`](../../w9-swarm/references/dispatch-patterns.md) 写清目标切片、必读路径、共享契约、权限边界、验证命令与运行安全约束（禁递归派生子代理、禁交互命令、禁前台常驻进程、同一错误最多重试 2 次即停）；同波次无依赖任务一次性并发派发，按宿主唤醒回收，严禁 `sleep` 轮询。
5. **动态补兵、主线程集成与交付盲审门禁**：审阅各子代理证据并按新发现动态追加波次；任一子代理失败或超时时，保留原模型、错误原因与已有进展并用 `task_cancel` 止损（严禁在同一失败模型盲目重试），写入切片先核查/清理脏改动，直接切换另一合规可用替代子代理接力完成该切片（单切片最多替换 2 次防循环）并明确标注“替代模型结果”；最终由主线程统一合并切片、消解接口差异并运行完整构建/测试/运行态与视觉核验。若选「交付门禁」，保持任务目标驱动停止（不触发 100 项循环与自动提交），对高风险关键波次可按需前置审，主线程全量实测通过后冻结工作区并选派 3–5 席跨厂商独立盲审（套用 [`../../w9-multi-agent-review/references/prompts.md`](../../w9-multi-agent-review/references/prompts.md)，集齐全部有效结论且 $N/N$ 全票 `PASS` 方可交付；`FAIL` 定点返工后新建同等规模 $N$ 席重审，最多返工 3 次，超限标阻塞待人工决策），以精炼协同摘要表、实测与门禁证据交付。
