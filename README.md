# W9Stack

面向 **软件工程研发** 与 **科研计算/论文支持** 双主线的个人 AI Agent 工作流栈（Agent Skill Stack）。

灵感参考 [pstack](https://github.com/cursor/plugins) 的分层路由架构（`Config → Mode → Playbooks → Leaf Skills & Principles`），但从零面向 **多宿主协同**（T3 Code / Codex / Claude Code / Antigravity）与 **持续演进** 重新设计，与原版 `pstack` 及其他第三方 Skill 平行共存、互不取代。

---

## 架构总览（四层模型）

```text
L0  配置与适配层      w9-setup                → ~/.agents/w9stack-models.yaml（角色→模型池、预算、禁 fable 5.2）
L1  总控与演进层      w9-mode / w9-help / w9-evolve
L2  场景剧本层        skills/w9-mode/playbooks/*.md + skills/w9-mode/references/paper-pipeline/（双主线剧本与科研细则手册）
L3  原子能力与原则    skills/<domain-skill>/ + skills/w9-mode/principles/*.md（按需加载）
```

> 组件层级选择判据见 [docs/extending.md](docs/extending.md)。

---

## 内置组件清单

### 1. 控制与演进技能（4 个）

| 命令 / Skill | 职责 |
| :--- | :--- |
| `/w9-mode` | W9Stack 总控模式：硬性门禁、原则按需触发、多模型编排、研发/科研 Playbook 路由 |
| `/w9-help` | 导航与选型助手：按场景推荐 Playbook、Skill 或 Principle，不越权改动文件 |
| `/w9-setup` | 交互式配置各角色模型与推理预算，写入跨宿主通用的 `~/.agents/w9stack-models.yaml` |
| `/w9-evolve` | 自进化复盘与扩展引擎：从当前会话或历史线程多视角挖掘踩坑与纠偏，过滤产出分级改进建议，经用户拍板后落盘校验同步 |

### 2. 领域自研技能（10 个，持续扩展）

| 命令 / Skill | 定位 |
| :--- | :--- |
| `/w9-better-100x` | 跨项目/论文/方案通用：代码/软件任务启动必选普通模式（四维许愿透镜 L1~L4）或 Super 模式（叠加 9 项 100x 极致目标），非代码任务直走普通模式；自主尽调并提问对齐至 99.9%，支持纯诊断/单维点菜与不限个数合规子代理高杠杆交付 |
| `/w9-swarm` | 弹性多子代理协同引擎：主线程按复杂度主动调度不限个数子代理（禁 `fable 5.2`），启动弹窗选协同策略（自动判断 / 分治并行 / 同题赛马）与验收门禁（纯并行 / 交付门禁·联动 `/w9-multi-agent-review` 3–5 席全票盲审，目标完成即停不进 100 项循环），契约先行、写隔离并发与主线程集成实测 |
| `/w9-multi-agent-review` | 过程质量门禁：启动选单线串行或多线（联动 `/w9-swarm` 并行切片）+ 原子单元拆解 + 净增量基线快照 + 按情况选派 3–5 个跨厂商模型中立盲审（全票 `PASS`）+ 3–5 轻量投票 |
| `/w9-optimize-loading` | 慢速连接禁缓存下，在移动端与桌面端检查加载及交互布局偏移，并从根因修复（预留空间、设置尺寸、表格数字、等尺寸骨架） |
| `/w9-autopilot` | 自动化 Bot 设计师：访谈厘清 Goal vs. Process、隐性规则与反馈闭环，在 T3 Code 落盘独立单职责项目、脚本、试跑与定时/Webhook 自动巡航 |
| `/w9-state-breaker` | 隐式状态机击穿闭环：找出应用中所有隐式状态机，构建并持续强化路径击穿检查器循环修 bug，在不破坏功能前提下同步提升 UX/DX/AX，每轮先同步 `main` 直至零问题 |
| `/w9-rules-to-tests` | 用自动化检查替代可强制执行的指令，通过盲法消融评估精简智能体上下文 |
| `/w9-find-10x` | 根据当前项目列出可提升的方向，按用户选择寻找 10 倍提升的机会 |
| `/w9-rsync-simple` | 以 rsync 般的简洁标准审视与打磨软件：目的简单、架构简单、设计简单、实现简单、用户用起来也简单 |
| `/w9-product-craft` | **自动触发**（亦可手动调用）：面向用户界面、交互流程、产品文案、Demo 与 Onboarding 的视觉去噪、渐进交互、人话文案与产品哲学准则 |

### 3. 双主线场景剧本（`skills/w9-mode/playbooks/`，10 套）

| 分类 | Playbook | 核心闭环 |
| :--- | :--- | :--- |
| **跨领域** | `alignment-delivery` | 项目/论文/方案深度体检或高杠杆改造 → 联动 `/w9-better-100x` 四维许愿透镜诊断、99.9% 对齐或纯诊断体检与弹性多子代理交付 |
| **跨领域** | `swarm-orchestration` | 复杂跨模块/多维度任务 → 联动 `/w9-swarm` 弹性调度不限个数合规子代理并发推进与主线程实测集成 |
| **研发主线** | `feature` | 新功能开发 → 领域建模 → 原子实现 → 真实验证 |
| **研发主线** | `bug-fix` | 缺陷治理 → 先复现 → 追根因 → 回归验证 |
| **研发主线** | `software-testing` | 软件测试循环 → 每轮从预设技能（`/w9-better-100x`、`/w9-state-breaker`、`/w9-rules-to-tests`、`/w9-find-10x`、`/w9-optimize-loading`、`/w9-rsync-simple`）任选其一执行，或选择结束 |
| **研发主线** | `review-gate` | 高质量/长循环打磨 → 联动 `/w9-multi-agent-review` 选派 3–5 个独立模型盲审推进 |
| **研发主线** | `loading-cls-audit` | 加载与交互布局偏移治理 → 联动 `/w9-optimize-loading` 慢速连接禁缓存双端排查与根因修复 |
| **研发主线** | `ui-polish` | 去模板化 UI/UX 精修 → 视觉方向对齐 → 渲染并实看前后截图 |
| **跨领域** | `auto-bot-design` | 重复工作自动化托管 → 联动 `/w9-autopilot` 访谈设计独立单职责 Bot 与自动巡航 |
| **科研主线（唯一）** | `paper-pipeline` | 科研全自动流水线（Stage 0–8 九阶段第一性原理闭环 + 返修回环）：启动盘点 → 前沿侦察 → 假设立项 → 协议冻结 → Kill-Test 探针 → 全量证据独立复核 → 主张账本与大纲 → 图表先行与成文 → 实渲染、3–5 席模拟审稿与零改动封包；配 4 份操作手册（[`skills/w9-mode/references/paper-pipeline/`](skills/w9-mode/references/paper-pipeline/)），兼容三大范式（A/B/C1–C3）与 LaTeX/DOCX/MD 全载体（子代理换模须用户显式授权） |

### 4. 核心原则库（`skills/w9-mode/principles/`，13 条）

原则统一收拢在 `w9-mode/principles/*.md` 中**按需加载**，避免污染顶层 `/skill` 列表与上下文描述预算：
- 需求与克制：`investigate-before-asking`、`align-to-999`、`high-leverage-restraint`、`wishful-leverage-lenses`
- 工程与架构：`fix-root-causes`、`model-the-domain`、`atomic-verifiable-units`
- 证据与科研：`prove-it-works`、`evidence-boundary`、`clean-replay-reproducibility`
- 协同与演进：`cross-provider-blind-review`、`guard-context-and-boundaries`、`encode-lessons-in-structure`

---

## 快速开始

### 1. 校验仓库结构与规范

```bash
python3 scripts/validate.py
```

### 2. 安装到本机统一 Skill 目录（`~/.agents/skills/`）

```bash
# 预览将同步的技能
python3 scripts/install.py --dry-run

# 实体同步安装到 ~/.agents/skills/（默认不碰非 W9Stack 技能）
python3 scripts/install.py

# 如环境配置了多机同步脚本，可在安装后一键触发同步校验
python3 scripts/install.py --sync-macs
```

### 3. 配置模型角色映射（可选，首次推荐）

在任意支持 Agent Skills 的宿主会话中运行：

```text
/w9-setup
```

### 4. 启动任务

```text
/w9-mode <描述你的目标与验收标准>
```

---

## 持续扩展 W9Stack

使用脚手架脚本快速生成新组件骨架并自动注册到 [`stack.json`](stack.json)：

```bash
# 新增独立领域 Skill
python3 scripts/new_component.py skill my-new-skill --summary "一句话描述（≤160字）"

# 新增场景 Playbook（研发或科研）
python3 scripts/new_component.py playbook perf-profiling --track engineering --summary "性能剖析闭环"

# 新增原子原则
python3 scripts/new_component.py principle zero-silent-fallback --summary "严禁静默降级或隐藏失败"
```

编写完内容后运行 `python3 scripts/validate.py && python3 scripts/install.py` 即可生效。也可以在任务结束后直接调用 `/w9-evolve` 辅助完成复盘沉淀。
