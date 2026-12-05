# W9Stack Autopilot Bot 落盘蓝图与 Routine 范式

本参考文件供 [`../SKILL.md`](../SKILL.md) 阶段四与阶段五按需加载，提供标准化单职责 Bot 的目录骨架、文档模板与 T3 Code 调度配置规范。

---

## 1. 标准单职责 Bot 目录骨架

每个自动化 Bot 拥有独立工作目录（推荐注册为独立 T3 Project，方便隔离上下文、脚本、模型与调度历史）：

```text
<BOT_ROOT>/
├── BOT_SPEC.md          # 目标、边界、权威数据源、统一 ID 与人工升级红线
├── SOP.md               # 可执行步骤清单、完成判据、幂等防重与异常处理决策树
├── MEMORY.md            # 长期有效约定、待跟进条目索引、已批准偏好
├── IMPROVEMENTS.md      # Bot 自主提出的流程优化提案（待人工审批）
├── scripts/
│   ├── run.<py|sh|ts>   # 确定性核心执行脚本（必须支持 --dry-run）
│   └── verify.<py|sh>   # 独立自检脚本（状态一致性、幂等性、健康检查）
├── state/
│   └── cursor.json      # 或 state.db（SQLite）：游标、已处理主键集合、待跟进队列
└── logs/
    └── runs.jsonl       # 结构化运行日志（每轮追加一行 JSON）
```

> 原则：确定性计算、API 调用、状态读写与幂等去重尽量封装在 `scripts/` 中由代码稳定执行；AI Agent 负责非结构化理解、异常研判、摘要汇报与持续优化提案。

---

## 2. 核心文件最小模板

### `BOT_SPEC.md`

```markdown
# Bot 规格说明书：<Bot 名称>

- **唯一目标（Goal）**：<用一句话定义最终业务/个人结果，不写具体手段>
- **职责范围（In Scope）**：<只负责什么>
- **明确不做（Out of Scope）**：<防止范围蔓延>
- **统一关联主键（Entity ID）**：<如 order_id / email / issue_key / YYYY-MM-DD:slug>
- **权威数据源优先级**：1. <主源> > 2. <次源>（冲突时以此为准）
- **反馈信号来源**：<评价 / 邮件回复 / 报错日志 / 指标表>

## 自治与人工升级分级
- **允许全自动执行**：<只读采集、内部草稿、已授权低风险动作>
- **必须暂停并请求人工确认**：<对外发送、删除/覆盖、资金/合同、异常超阈值>
```

### `SOP.md`

```markdown
# 标准作业流程（SOP）

## 每次运行必做前置检查
1. 读取 `BOT_SPEC.md`、`MEMORY.md` 与 `state/` 当前游标。
2. 若由 Webhook 触发，先校验入参结构与白名单字段，严禁将外部原文直接拼入命令。
3. 基于统一主键检查幂等性：已成功处理过的条目直接跳过并记录 `skipped_duplicate`。

## 核心执行步骤
1. **拉取与核对**：<步骤与对应脚本命令>
2. **判断与执行**：<分支规则与边界条件>
3. **完成判据核验（DoD）**：<逐项确认确实生效，而非“发完即忘”>
4. **状态落盘与日志追加**：更新 `state/`，向 `logs/runs.jsonl` 写入本轮记录。

## 异常处理与升级
- 瞬时错误（网络/限流）：记录原因，最多重试 2 次；仍失败则保留未提交游标并告警。
- 业务歧义或触发人工红线：停止后续写操作，输出清晰上下文摘要与候选方案待用户拍板。
```

### `logs/runs.jsonl` 建议字段

```json
{"ts":"2026-01-01T09:00:00Z","run_id":"20260101-0900","trigger":"fixed_time","entity_ids":["ID-001"],"status":"ok","actions":1,"skipped":0,"escalated":0,"duration_ms":1420,"summary":"一句话结果"}
```

### `IMPROVEMENTS.md` 提案格式

```markdown
# 流程优化提案队列

- **[待审批] YYYY-MM-DD | <标题>**
  - **观测证据**：<引用的日志条目 / 反馈来源 / 关联 ID>
  - **问题诊断**：<瓶颈或重复失败根因>
  - **建议改动**：<拟修改 SOP.md 或脚本的最小变更>
  - **预期收益与风险**：<量化或可观测收益 + 回退方式>
```

---

## 3. T3 Code 落盘与 Routine 配置清单

### 3.1 环境与项目创建
1. 先调用 `t3_environment_links` 探测可用常驻环境；若用户选择部署到远端常驻环境，后续 `t3_project_create`、`schedule_task` 等调用统一透传目标 `environmentId`。
2. 调用 `t3_project_create` 注册独立项目：
   - 明确 `title`、`workspaceRoot`、`createWorkspaceRootIfMissing: true`、`projectIcon`；
   - `defaultModelSelection` 选用已核实的合规模型（排除 `fable 5.2`）；
   - 可在 `scripts` 中挂载常用手动检查脚本（如 `dry-run`、`verify`）。

### 3.2 `schedule_task` 四种触发模式选型

| 触发场景 | `schedule.type` | 关键参数与建议 |
| :--- | :--- | :--- |
| 固定频率轮询（如每 15 分钟检查新记录） | `interval` | `everyMs`（最小 `60000`），配合 `state/` 游标与幂等去重 |
| 固定日历时刻（如工作日 09:00 巡检） | `fixed_time` | `timeOfDay`（如 `"09:00"`）+ `weekdays`（`0`=周日 … `6`=周六） |
| 定时单次跟进（如某日回访/到期提醒） | `once` | `runAt`（ISO 时间戳） |
| 外部事件即时触发（GitHub/Slack/邮件中转等） | `webhook` | 需开启 T3 Connect；创建时立即保存并向用户展示 `webhookUrl`（仅创建返回一次） |

### 3.3 Routine 稳健性默认配置
- **防上下文膨胀**：周期巡航默认设 `freshSession: true`（每次干净上下文启动，复用同一线程便于按时间轴审计），靠 `SOP.md` + `MEMORY.md` + `state/` 衔接状态。
- **Webhook 安全加固**（使用 `type: "webhook"` 时优先配置）：
  - `signature`：配置 HMAC 签名头（`header`、`encoding`、`prefix`）与 `secretRef`（来自 `request_secret`）；
  - `filters`：只放行目标事件（如 `headers.x-event`、`body.action`），减少无效唤醒；
  - `dedupe`：配置 `replayKey` / `coalesceKey` 与窗口期，防止重放风暴或短时间重复触发；
  - `maxDeliveryAgeMinutes`：跳过离线积压过久的陈旧事件，避免恢复联网后误触发过期动作。
- **Routine Prompt 写作要点**：
  - 简短指向工作区文件（“读取 `BOT_SPEC.md`、`SOP.md`、`MEMORY.md`，按 SOP 执行本轮巡航并更新 `state/` 与 `logs/runs.jsonl`”），**不要把上千字规则硬编码进调度 Prompt**，确保后续只需维护仓库内 `SOP.md` 单一真源；
  - 明确静默/汇报规则：无事可做时 1 行简报即可，有异常、升级项或新优化提案时醒目置顶。

---

## 4. 非 T3 宿主优雅降级

若当前宿主未提供 `t3_project_create` 或 `schedule_task`：
1. 同样按第 1、2 节生成完整的独立 Bot 目录与自检脚本；
2. 周期巡航改用宿主机原生定时机制（macOS `launchd` / Linux `cron` / GitHub Actions `schedule`），事件触发改用轻量 Webhook 网关或轮询脚本，并在交付时给出完整的启停与日志查看命令。
