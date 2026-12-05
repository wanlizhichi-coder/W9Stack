# Playbook: 单职责自动化 Bot 设计与托管（Autopilot Bot Design）

- **主线**：研发 / 个人与业务工作流自动化（跨领域通用）
- **适用场景**：要把一项重复工作、定期巡检或事件响应流程彻底托管出去，设计并落盘一个独立、可自检、可自我迭代且定时或事件驱动自动巡航的 Bot（或体检/升级已有 Bot）。
- **直接联动**：[`../../w9-autopilot/SKILL.md`](../../w9-autopilot/SKILL.md)
- **必读原则**：`investigate-before-asking`、`align-to-999`、`high-leverage-restraint`、`prove-it-works`、`guard-context-and-boundaries`

## 执行步骤

1. **环境尽调与入口分流**：先只读查证现有 T3 项目（`t3_project_list`）、已有调度任务（`list_scheduled_tasks`）、可达远端常驻环境（`t3_environment_links`）与模型配置；确认是新建单职责 Bot 还是升级既有 Bot，避免盲问或重复造轮子。
2. **目标与现状对齐（Goal vs. Process）**：把真正想达成的终局目标从既有手工步骤中剥离出来；接收用户的文字或语音转写 brain-dump，复述确认并主动给出更稳、更省的替代路径（如 API/CLI/脚本替代易碎点选），未确认前不抢跑落盘。
3. **隐性规则深挖与案例演练**：分批聚焦澄清权威数据源、决策约束、完成判据（DoD）、幂等防重与人工升级红线；用 1~2 个真实样例（含 1 个异常案例）走查推演并纠偏。
4. **反馈闭环与可观测性**：定好跨系统统一关联主键（Entity ID）、反馈信号来源、结构化运行日志与受控自进化机制（提案入 `IMPROVEMENTS.md`，经批准再改 `SOP.md`）；必要时补齐极简数据采集脚本/账本。
5. **独立落盘与受控试跑**：按 [`../../w9-autopilot/references/bot-blueprint.md`](../../w9-autopilot/references/bot-blueprint.md) 在选定环境创建独立 T3 Project（默认模型遵循 `../references/model-routing.md`）与工作区骨架，凭据一律走 `request_secret`；先跑 `--dry-run` 与至少 1 轮真实端到端试跑核验幂等与产出。
6. **Routine 托管与运维交付**：试跑验收通过后，配置 `schedule_task`（`interval` / `fixed_time` / `webhook` + 签名/过滤/去重 + `freshSession: true`）或 `watch_pull_request`，输出清晰运维清单（下次运行时间 / Webhook 配置 / 启停与迭代方式）。
