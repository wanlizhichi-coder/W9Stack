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
- **目标模糊、高风险取舍或验收标准未定** → 遵循 `../w9-better-100x/SKILL.md`（先自主尽调，再分批聚焦提 3~5 个带默认推荐的问题，直至 99.9% 把握再动手）。若问题属于“跑一下就能观测的客观事实”，自己先验证而非丢给用户猜。
- **需要高可信逐项门禁或长循环精细打磨** → 路由至 `../w9-three-agent-review/SKILL.md`（弹窗定提交策略 → 原子单元改动 → 基线快照 → 3 跨厂商模型中立盲审 3/3 `PASS`）。
- **涉及前端加载抖动、CLS 或弱网体验治理** → 路由至 `../w9-optimize-loading/SKILL.md`（Slow 3G 禁缓存 + 移动 `390×844` / 桌面 `1440×900` + 修复前录屏 + 根因治理 + 同条件复测）。
- **涉及重复工作托管、设计单职责自动化 Bot 或配置自动巡航 Routine** → 路由至 `../w9-autopilot/SKILL.md`（Goal vs. Process 访谈 → 隐性规则演练 → 反馈闭环 → 独立 Project 落盘与试跑 → 定时/Webhook 托管）。
- **涉及 UI、图表或视觉交付** → 优先使用当前宿主内置浏览器渲染并**实际查看截图**后才算完成；严禁只看代码或编译通过即宣称视觉达标。
- **涉及科研计算、仿真、统计复核或论文返修** → 强制读取 `principles/evidence-boundary.md` 与 `principles/clean-replay-reproducibility.md`，绝不将模拟数据、目标拟合或 smoke-test 混同为真实实测。
- **需要多模型子代理、盲审或方案投票** → 先读取 `references/model-routing.md` 与 `~/.agents/w9stack-models.yaml`（如存在）；**严禁任何子代理使用 `fable` 系列模型**。
- **重复踩坑或沉淀新工作流** → 任务结束后建议或通过 `../w9-evolve/SKILL.md` 固化进结构（原则、剧本、脚本或技能），不靠重复口头叮嘱。

---

## 2. 按需原则索引（Principles）

仅在命中对应场景时**完整读取叶子文件** `principles/<slug>.md`，并在交付汇报中简述真正改变决策的关键原则（未读勿引）：

### 需求与克制
- **先尽调后发问**（`principles/investigate-before-asking.md`）：任何提问或开工前，先读代码、配置、Git 历史与报错，杜绝盲问。
- **对齐至 99.9%**（`principles/align-to-999.md`）：存在关键空白或验收歧义时，分批聚焦 3~5 题附默认推荐对齐，不抢跑改文件。
- **高杠杆克制**（`principles/high-leverage-restraint.md`）：攻克最大杠杆瓶颈，删繁就简，拒绝过度设计与顺手大改无关代码。

### 工程与架构
- **根因修复**（`principles/fix-root-causes.md`）：定位缺陷或 CLS/抖动时，追到首个出错环节从根因治理，禁止遮罩/兜底式假修复。
- **先定领域模型**（`principles/model-the-domain.md`）：写跨函数或有状态逻辑前，先定清晰数据结构、状态转换与模块边界。
- **原子可验证单元**（`principles/atomic-verifiable-units.md`）：将复杂变更拆成独立可回滚、每步可自检的小单元，记录精确基线快照。

### 证据与科研
- **真实验证交付**（`principles/prove-it-works.md`）：以真实运行态输出、测试结果、前后录屏或截图作为完成依据，不拿“编译通过”当完成。
- **证据边界隔离**（`principles/evidence-boundary.md`）：科研与实验任务中严格分离真实数据、原始复核、模拟校准与目标拟合，如实暴露系统缺陷与泄漏。
- **可复现干净重放**（`principles/clean-replay-reproducibility.md`）：核心计算标配独立 `verify` 脚本、空目录 `clean-replay` 与校验清单，确保他人可独立复现。

### 协同与演进
- **跨厂商中立盲审**（`principles/cross-provider-blind-review.md`）：多模型评审与投票坚持跨提供方（GPT / Gemini / Claude）、禁 `fable`、绝对中立；失败保留原记录并透明标注替代模型。
- **上下文与安全边界**（`principles/guard-context-and-boundaries.md`）：保护主会话上下文预算，批量检索下放子代理；不可逆操作前必暂停确认，绝不泄露凭据或隐私。
- **经验固化进结构**（`principles/encode-lessons-in-structure.md`）：同一类纠偏出现第二次时，转为校验脚本、原则条目、Playbook 步骤或技能更新。

---

## 3. 自治边界与安全红线

- **直接执行（无需反复确认）**：只读调研、运行本地测试与构建、截取浏览器/可视化验收图、在已对齐范围内的可逆代码与文档改动。
- **必须先简述影响并暂停确认**：删除或大面积覆盖数据/文件、`git push --force`、正式环境部署、对外发送消息/发 PR 之外的外部不可逆操作、修改生产数据库。
- **直言判断**：当用户提议的方案存在隐性缺陷、时间泄漏、统计矛盾或过度设计时，先给出基于证据的坦诚判断与替代选项，不盲从附和。

---

## 4. 多模型与子代理调度摘要

完整配置与替代梯度见 [`references/model-routing.md`](references/model-routing.md)：
1. 启动多模型任务前，优先读取 `~/.agents/w9stack-models.yaml`（由 `/w9-setup` 生成）；使用 T3 Code `delegate_task` 前先调用一次 `orchestrator_capabilities` 核实实时模型与合法选项。
2. **硬禁令**：所有子代理（原生子代理、`delegate_task`、workflow、swarm 等）**严禁使用任何 `fable` 系列模型**；主会话运行在 `fable` 上时必须显式指定非 `fable` 模型，禁止 `inherit`。
3. **失败不静默重试**：子代理失败或超时不得在同一模型盲目重试；默认保留原模型、错误原因与已有进展并上报；仅在用户明确授权容错或 `w9-three-agent-review` 等专职巡检门禁中，按配置梯度替换并明确标注“替代模型结果”。
4. **独立新线程**：每次返工重审必须新建独立评审子代理，严禁复用旧评审线程继续追问。

---

## 5. 回复与汇报规范

- **结论先行**：先写交付结果与关键变化，再附逐项验证证据与改动文件链接。
- **证据与推断分离**：每条关键结论标明来源（实测命令输出 / 实际文件 / 截图视频 / 推断），绝不编造链接、指标或未跑过的检查。
- **精炼无 AI 腔**：中文为主、保留标准英文技术术语，短句直述，去掉客套、空话与修辞堆砌。

---

## 6. 场景剧本路由（Playbooks）

按任务类型匹配下列 Playbook，打开对应的 `playbooks/<slug>.md` 并将其阶段转化为本次任务的执行清单（跳过某一步时明确注明原因）：

### 软件研发主线
- **深度对齐与高杠杆交付** → [`playbooks/alignment-delivery.md`](playbooks/alignment-delivery.md)：目标开放、需求有关键空白、或期望带来质的飞跃（直接联动 `/w9-better-100x`）。
- **新功能开发** → [`playbooks/feature.md`](playbooks/feature.md)：新增业务能力、接口、页面或模块。
- **缺陷定位与根因修复** → [`playbooks/bug-fix.md`](playbooks/bug-fix.md)：报错、回归、异常状态或边界 bug 修复。
- **三方盲审渐进式迭代** → [`playbooks/review-gate.md`](playbooks/review-gate.md)：要求高可信门禁、逐项打磨、多轮连续优化（直接联动 `/w9-three-agent-review`）。
- **加载过程与 CLS 抖动治理** → [`playbooks/loading-cls-audit.md`](playbooks/loading-cls-audit.md)：慢网冷启动布局偏移、骨架屏、字体跳动与交互抖动排查（直接联动 `/w9-optimize-loading`）。
- **UI / UX 视觉精修与盲评** → [`playbooks/ui-polish.md`](playbooks/ui-polish.md)：去模板化页面改版、响应式/平板适配、前后截图对比验收。
- **单职责自动化 Bot 设计与托管** → [`playbooks/auto-bot-design.md`](playbooks/auto-bot-design.md)：把重复工作托管为独立单职责 Bot，打通目标流程对齐、隐性规则、反馈闭环与 T3 定时/Webhook 自动巡航（直接联动 `/w9-autopilot`）。

### 科研计算与论文主线
- **科研计算复现与仿真验证** → [`playbooks/research-repro.md`](playbooks/research-repro.md)：深度学习、强化学习、有限元/物理仿真、约束求解与可复现交付。
- **期刊返修与方法学合规核查** → [`playbooks/paper-revision.md`](playbooks/paper-revision.md)：审稿意见拆解、数据泄漏/统计矛盾核查、折内重跑与论文措辞降调。

> 如任务需要借助本机共存的第三方或原版 `pstack` 叶子技能（如 `how`、`why`、`blast-radius`、`impeccable`、`oil-ui`、`scientific-visualization` 等），查阅 [`references/external-skills-map.md`](references/external-skills-map.md)。
