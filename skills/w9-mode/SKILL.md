---
name: w9-mode
description: "W9Stack 总控模式：面向软件研发与科研计算双主线，提供硬性门禁、按需原则、跨厂商多模型编排与 Playbook 场景路由。"
disable-model-invocation: true
---

# W9Stack Mode（总控工作模式）

`W9Stack` 的统一执行入口。围绕 **先自主尽调 → 分批对齐 → 原子高杠杆执行 → 真实证据验收** 驱动软件研发与科研计算两类任务，并与本机既有技能（含原版 `pstack` 与专业领域技能）平滑共存。

> 相对路径约定：同级自研 Skill 位于 `../<skill-name>/SKILL.md`；本模式剧本位于 `playbooks/<slug>.md`；原子原则位于 `principles/<slug>.md`；模型配置优先读取 `~/.agents/w9stack-models.yaml`。

---

## 1. 硬性触发器（Non-negotiables）

命中下列条件时直接按指针执行，不得口头略过：

- **开工首条响应** → 先自主查证仓库与上下文可确认的事实，再向用户简要复述目标、问题边界与最小闭环方案；严禁询问能直接从代码、配置或日志查到的事实。
- **目标模糊、高风险取舍、需对项目/论文/方案做四维极致审视或验收标准未定** → 遵循 `../w9-better-100x/SKILL.md`（代码任务启动必选普通/Super 双模式：四维许愿透镜或叠加 9 项 100x 目标，非代码任务直走普通模式；支持完整 99.9% 对齐交付或纯诊断/单维点菜，并按复杂度弹性调度不限个数合规子代理协同）。若问题属于“跑一下就能观测的客观事实”，自己先验证而非丢给用户猜。
- **任务跨模块、探索面广或适合多路并行加速** → 路由至 `../w9-swarm/SKILL.md`（弹窗选协同策略「自动/分治并行/同题赛马」与验收门禁「纯并行/交付门禁·搭配 `w9-multi-agent-review` 3–5 席全票盲审」，按复杂度主动调度不限个数子代理，契约先行、写隔离并发与主线程集成实测；模型红线遵循 `references/model-routing.md`）。
- **需要高可信逐项门禁或长循环精细打磨** → 路由至 `../w9-multi-agent-review/SKILL.md`（弹窗定提交策略 → 原子单元改动 → 基线快照 → 按情况选派 3–5 个跨厂商独立模型中立盲审全票 `PASS`）。
- **涉及前端加载抖动、CLS 或弱网体验治理** → 路由至 `../w9-optimize-loading/SKILL.md`（慢速连接禁缓存 + 移动/桌面宽度 + 加载与交互布局偏移排查及根因修复）。
- **涉及重复工作托管、设计单职责自动化 Bot 或配置自动巡航 Routine** → 路由至 `../w9-autopilot/SKILL.md`（Goal vs. Process 访谈 → 隐性规则演练 → 反馈闭环 → 独立 Project 落盘与试跑 → 定时/Webhook 托管）。
- **涉及 UI、图表或视觉交付** → 产品界面、交互、文案、Demo 与 Onboarding 遵循 `../w9-product-craft/SKILL.md`；优先使用当前宿主内置浏览器渲染并**实际查看截图**后才算完成；严禁只看代码或编译通过即宣称视觉达标。
- **涉及科研课题、文献调研、实验复现、论文写作或期刊返修** → 统一路由至唯一科研主干 `playbooks/paper-pipeline.md`（Stage 0–8 第一性原理闭环 + 返修回环，配套 4 份操作手册位于 `references/paper-pipeline/`；关键分歧经 3–5 席跨厂商投票定案，不内置换模授权），强制遵守 `principles/evidence-boundary.md` 与 `principles/clean-replay-reproducibility.md`，绝不将模拟/smoke 结果混同为真实实测，严禁捏造数字或文献。
- **需要多模型子代理、盲审或方案投票** → 先读取 `references/model-routing.md` 与 `~/.agents/w9stack-models.yaml`（如存在）；**严禁任何子代理使用 `fable 5.2`（`claude-fable-5-2`）**。
- **重复踩坑、会话复盘或沉淀新工作流** → 任务结束后通过 `../w9-evolve/SKILL.md` 从当前会话（或指定线程）多视角挖掘问题、产出分级改进建议，经用户拍板后固化进结构（脚本、现有组件、原则、剧本或技能），不靠重复口头叮嘱。

---

## 2. 按需原则索引（Principles）

仅在命中对应场景时**完整读取叶子文件** `principles/<slug>.md`，并在交付汇报中简述真正改变决策的关键原则（未读勿引）：

### 需求与克制
- **先尽调后发问**（`principles/investigate-before-asking.md`）：任何提问或开工前，先读代码、配置、Git 历史与报错，杜绝盲问。
- **对齐至 99.9%**（`principles/align-to-999.md`）：存在关键空白或验收歧义时，分批聚焦 3~5 题附默认推荐对齐，不抢跑改文件。
- **高杠杆克制**（`principles/high-leverage-restraint.md`）：攻克最大杠杆瓶颈，删繁就简，拒绝过度设计与顺手大改无关代码。
- **四维许愿式杠杆透镜**（`principles/wishful-leverage-lenses.md`）：跨项目、论文与方案通用，用 100x 跃升 / 50% 减法 / 缺陷转属性测试 / 隐式不变量证明或反例做诊断发散，再以克制与证据收敛落地。

### 工程与架构
- **根因修复**（`principles/fix-root-causes.md`）：定位缺陷或 CLS/抖动时，追到首个出错环节从根因治理，禁止遮罩/兜底式假修复。
- **先定领域模型**（`principles/model-the-domain.md`）：写跨函数或有状态逻辑前，先定清晰数据结构、状态转换与模块边界。
- **原子可验证单元**（`principles/atomic-verifiable-units.md`）：将复杂变更拆成独立可回滚、每步可自检的小单元，记录精确基线快照。

### 证据与科研
- **真实验证交付**（`principles/prove-it-works.md`）：以真实运行态输出、测试结果、前后录屏或截图作为完成依据，不拿“编译通过”当完成。
- **证据边界隔离**（`principles/evidence-boundary.md`）：科研与实验任务中严格分离真实数据、原始复核、模拟校准与目标拟合，如实暴露系统缺陷与泄漏。
- **可复现干净重放**（`principles/clean-replay-reproducibility.md`）：核心计算标配独立 `verify` 脚本、空目录 `clean-replay` 与校验清单，确保他人可独立复现。

### 协同与演进
- **跨厂商中立盲审**（`principles/cross-provider-blind-review.md`）：多模型评审与投票坚持跨提供方（GPT / Gemini / Claude）、禁 `fable 5.2`、绝对中立；失败保留原记录并透明标注替代模型。
- **上下文与安全边界**（`principles/guard-context-and-boundaries.md`）：保护主会话上下文预算，批量检索下放子代理；不可逆操作前必暂停确认，绝不泄露凭据或隐私。
- **经验固化进结构**（`principles/encode-lessons-in-structure.md`）：同一类纠偏出现第二次时，转为校验脚本、原则条目、Playbook 步骤或技能更新。

---

## 3. 自治边界与安全红线

- **直接执行（无需反复确认）**：只读调研、运行本地测试与构建、截取浏览器/可视化验收图、在已对齐范围内的可逆代码与文档改动。
- **必须先简述影响并暂停确认**：删除或大面积覆盖数据/文件、`git push --force`、正式环境部署、对外发送消息/发 PR 之外的外部不可逆操作、修改生产数据库。
- **直言判断**：当用户提议的方案存在隐性缺陷、时间泄漏、统计矛盾或过度设计时，先给出基于证据的坦诚判断与替代选项，不盲从附和。

---

## 4. 多模型与子代理调度摘要

完整配置与替代梯度见 [`references/model-routing.md`](references/model-routing.md)，弹性并发编排规范见 [`../w9-swarm/SKILL.md`](../w9-swarm/SKILL.md)：
1. 启动多模型任务前，优先读取 `~/.agents/w9stack-models.yaml`（由 `/w9-setup` 生成）；使用 T3 Code `delegate_task` 前先调用一次 `orchestrator_capabilities` 核实实时模型与合法选项。
2. **硬禁令**：所有子代理**严禁使用 `fable 5.2`（`claude-fable-5-2`）**；主会话运行在 `fable 5.2` 上时必须显式指定非 `fable 5.2` 模型，禁止 `inherit`（完整细则见 `references/model-routing.md`）。
3. **弹性并行协同**：主线程根据任务复杂度主动调度不限个数的合规子代理协同提效（只读探索自由并发，写入切片先定契约并落实白名单或 worktree 隔离）；极简小改动直接主线程闭环，不为并行而并行。
4. **失败不静默重试**：子代理失败或超时不得在同一模型盲目重试；默认保留原模型、错误原因与已有进展并上报；仅在用户明确授权容错，或用户直接显式发起独立 `/w9-multi-agent-review`（专职巡检门禁）与用户已显式授权容错接力的独立 `/w9-swarm` 时，才按配置梯度切换合规替代模型接力并明确标注“替代模型结果”（`paper-pipeline` 不内置容错换模授权，其内部联动的 `/w9-swarm`、`/w9-multi-agent-review` 与方案投票均不自动继承换模授权，须用户显式授权容错）。
5. **独立新线程**：每次返工重审必须新建独立评审子代理，严禁复用旧评审线程继续追问。

---

## 5. 回复与汇报规范

- **结论先行**：先写交付结果与关键变化，再附逐项验证证据与改动文件链接。
- **证据与推断分离**：每条关键结论标明来源（实测命令输出 / 实际文件 / 截图视频 / 推断），绝不编造链接、指标或未跑过的检查。
- **精炼无 AI 腔**：中文为主、保留标准英文技术术语，短句直述，去掉客套、空话与修辞堆砌。

---

## 6. 场景剧本路由（Playbooks）

按任务类型匹配下列 Playbook，打开对应的 `playbooks/<slug>.md` 并将其阶段转化为本次任务的执行清单（跳过某一步时明确注明原因）：

### 软件研发主线
- **深度对齐与高杠杆交付** → [`playbooks/alignment-delivery.md`](playbooks/alignment-delivery.md)：跨软件项目、学术论文与方案文档通用，结合四维许愿透镜打破局部微调、对齐至 99.9% 或做纯诊断体检（直接联动 `/w9-better-100x`）。
- **弹性多子代理并发协同** → [`playbooks/swarm-orchestration.md`](playbooks/swarm-orchestration.md)：任务跨模块、需广度尽调或适合多路并发加速时，由主线程按复杂度主动调度不限个数合规子代理协同推进（直接联动 `/w9-swarm`）。
- **新功能开发** → [`playbooks/feature.md`](playbooks/feature.md)：新增业务能力、接口、页面或模块。
- **缺陷定位与根因修复** → [`playbooks/bug-fix.md`](playbooks/bug-fix.md)：报错、回归、异常状态或边界 bug 修复。
- **多子代理会审渐进式迭代** → [`playbooks/review-gate.md`](playbooks/review-gate.md)：要求高可信门禁、逐项打磨、多轮连续优化，按情况选派 3–5 席跨厂商盲审（直接联动 `/w9-multi-agent-review`）。
- **加载过程与 CLS 抖动治理** → [`playbooks/loading-cls-audit.md`](playbooks/loading-cls-audit.md)：慢网冷启动布局偏移、骨架屏、字体跳动与交互抖动排查（直接联动 `/w9-optimize-loading`）。
- **UI / UX 视觉精修与盲评** → [`playbooks/ui-polish.md`](playbooks/ui-polish.md)：去模板化页面改版、响应式/平板适配、前后截图对比验收。
- **单职责自动化 Bot 设计与托管** → [`playbooks/auto-bot-design.md`](playbooks/auto-bot-design.md)：把重复工作托管为独立单职责 Bot，打通目标流程对齐、隐性规则、反馈闭环与 T3 定时/Webhook 自动巡航（直接联动 `/w9-autopilot`）。
- **软件测试循环** → [`playbooks/software-testing.md`](playbooks/software-testing.md)：软件测试专用菜单循环，每轮让用户从预设测试技能（`/w9-better-100x`、`/w9-state-breaker`、`/w9-rules-to-tests`、`/w9-find-10x`、`/w9-optimize-loading`、`/w9-rsync-simple`）中选一项执行，或选择结束。

### 科研计算与论文主线（唯一主干）
- **科研全自动流水线（Stage 0–8 九阶段端到端闭环）** → [`playbooks/paper-pipeline.md`](playbooks/paper-pipeline.md)：按第一性原理贯穿「启动盘点 → 前沿侦察 → 假设立项 → 方案与协议 → 最小探针与 Kill-Test → 全量证据生产与复核 → 主张冻结与叙事蓝图 → 图表先行与成文 → 实渲染、模拟审稿与初稿封包」（含返修回环），配套 4 份按需操作手册位于 `references/paper-pipeline/`（[`automation-protocols.md`](references/paper-pipeline/automation-protocols.md)、[`stages-discovery-to-pilot.md`](references/paper-pipeline/stages-discovery-to-pilot.md)、[`stages-evidence-to-draft.md`](references/paper-pipeline/stages-evidence-to-draft.md)、[`domain-and-format-adapters.md`](references/paper-pipeline/domain-and-format-adapters.md)），兼容三大范式（A/B/C1–C3）与 LaTeX/DOCX/MD 全载体，自动推进并经 3–5 席跨厂商多子代理投票自主决策（子代理换模须遵循用户容错授权边界）。

> 如任务需要借助本机共存的第三方或原版 `pstack` 叶子技能（如 `how`、`why`、`blast-radius`、`impeccable`、`oil-ui`、`scientific-visualization` 等），查阅 [`references/external-skills-map.md`](references/external-skills-map.md)。
