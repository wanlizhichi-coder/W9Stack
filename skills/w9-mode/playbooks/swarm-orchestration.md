# Playbook: 弹性多子代理并发协同（Swarm Orchestration）

- **主线**：研发 / 科研计算与多维度复杂任务（跨领域通用）
- **适用场景**：任务跨多个模块、需要大范围并行尽调、多路互不干扰的代码/测试实施、多方案探索竞赛，或任何通过主线程按复杂度动态调度不限个数子代理可显著提效的场景。
- **直接联动**：[`../../w9-swarm/SKILL.md`](../../w9-swarm/SKILL.md) 及 [`../../w9-swarm/references/dispatch-patterns.md`](../../w9-swarm/references/dispatch-patterns.md)
- **必读原则**：`investigate-before-asking`、`model-the-domain`、`guard-context-and-boundaries`、`cross-provider-blind-review`、`prove-it-works`

## 执行步骤

1. **极速尽调与复杂度分级**：主线程先只读摸清仓库骨架、任务依赖图（DAG）与验证方式；评估复杂度档位（L0 极简直出不强行拆代理；L1~L3 按独立切片数主动决定 1 到不限个数的子代理与波次，绝不为并行而并行）。
2. **核实实时非 `fable` 模型池**：读取 `~/.agents/w9stack-models.yaml`（如存在），并在 T3 Code 环境下调用一次 `orchestrator_capabilities` 核实可用模型与参数；**所有子代理严禁选用 `fable 5.2` 及任何 `fable` 系列模型**（主线程为 `fable` 时显式指定非 `fable` 模型，禁止 `inherit`）。
3. **冻结共享契约与写隔离设计**：只读子代理可无上限共享并发；写入型子代理必须先由主线程冻结共享接口契约，并强制落实「互不相交的路径白名单」或「独立 worktree（`isolation: "worktree"`）隔离」，杜绝并发写冲突。
4. **整波次批量派发自足简报**：套用 [`../../w9-swarm/references/dispatch-patterns.md`](../../w9-swarm/references/dispatch-patterns.md) 写清目标切片、必读路径、共享契约、权限边界、验证命令与运行安全约束（禁递归派生子代理、禁交互命令、禁前台常驻进程、同一错误最多重试 2 次即停）；同波次无依赖任务一次性并发派发，按宿主唤醒回收，严禁 `sleep` 轮询。
5. **动态补兵、故障替代接力、主线程集成与全量实测**：审阅各子代理证据并按新发现动态追加波次；任一子代理失败或超时时，保留原模型、错误原因与已有进展并用 `task_cancel` 止损（严禁在同一失败模型盲目重试），写入切片先核查/清理脏改动，直接切换另一可用非 `fable` 替代子代理接力完成该切片（单切片最多替换 2 次防循环）并明确标注“替代模型结果”；最终由主线程统一合并切片、消解接口差异并运行完整构建/测试/运行态与视觉核验，以精炼协同摘要表与实测证据交付。
