---
name: w9-help
description: "W9Stack 导航与选型助手：按任务场景推荐匹配的 Playbook、Skill、原则或扩展方式，只给建议与示例命令，不越权改动文件。"
disable-model-invocation: true
---

# W9Stack Help（导航与选型助手）

回答关于 `W9Stack` 的使用、选型、配置与扩展问题。**纯咨询模式下只给精准结论与可直接发送的提示词，不主动开工改文件。**

> 如果用户的真实意图是立刻执行任务（如“用 w9-mode 修这个 bug”），直接加载 `../w9-mode/SKILL.md` 按对应 Playbook 执行，无需停在帮助页。

---

## 1. 快速诊断当前环境状态

仅当与用户问题相关时检查并提示：
1. 检查 `~/.agents/w9stack-models.yaml` 是否存在：若缺失且问题涉及模型调度、盲审或成本预算，提醒用户可运行 `/w9-setup` 生成跨宿主角色模型配置。
2. 检查 W9Stack 源码仓库是否存在（默认 `~/Development/KCKJ/W9Stack`）：当用户问“如何新增 Skill/Playbook/Principle”时，给出对应脚手架命令与校验步骤。

---

## 2. 按场景选型速查表

| 你想做什么 | 推荐入口 | 说明 |
| :--- | :--- | :--- |
| 任意非琐碎研发/科研任务，需要标准门禁 | `/w9-mode <目标与验收标准>` | 自动匹配双主线 Playbook 与核心原则 |
| 项目/论文/方案深度体检、打破局部微调、对齐至 99.9% 再高杠杆交付 | `/w9-better-100x <目标或仅诊断/指定透镜>` | 代码任务启动必选普通模式（四维透镜 L1~L4）或 Super 模式（叠加 9 项 100x 目标），非代码任务直走普通模式；支持纯诊断/单维点菜与按复杂度自主调度 3–128 个合规子代理 |
| 任务复杂跨模块，希望主线程自主调度 3–128 个子代理并行提效 | `/w9-swarm <任务目标与范围>` | 启动先选协同策略（自动/分治并行/同题赛马）与验收门禁（纯并行/交付门禁·联动 `w9-multi-agent-review` 3–128 席全票盲审，做完即停不进 100 项循环），按复杂度自主派发 3–128 个合规子代理（禁 `fable 5.2`） |
| 按原子单元小步推进，每步自主选派 3–128 个跨厂商模型全票盲审 PASS | `/w9-multi-agent-review <范围与停止条件>` | 启动先选单线串行或多线（联动 `w9-swarm` 并行切片），再选自动提交合并并推送或人工终审；默认 100 项优化 |
| 排查慢速连接禁缓存下的加载与交互布局偏移 | `/w9-optimize-loading <页面或地址>` | 移动/桌面宽度加载与点击主要流程 → 记录偏移 → 根因修复 |
| 排查界面动画中途打断与快速连点跳变/吞点击 | `/w9-interrupt-ui <页面或组件>` | 中途打断与快速连点压测 → 从当前态平滑过渡与即时切态根因修复 |
| 把生硬切页、弹窗与重排改造为跨端连续过渡动画 | `/w9-motion-continuity <范围或端>` | 先盘点输出 Top 10 清单等挑号 → 按平台官方共享元素 API 逐条实施与无障碍自检 |
| 把一项重复工作访谈设计并托管成独立自动巡航 Bot | `/w9-autopilot <想甩手的工作或目标>` | 厘清 Goal/Process → 挖隐性规则与反馈闭环 → 独立 Project 试跑 + 定时/Webhook |
| 找出所有隐式状态机并构建检查器循环击穿修复直至零问题 | `/w9-state-breaker` | 每轮先同步 `main` → 穷举路径击穿状态机 → 修 bug 并强化检查器 → 同步提升 UX/DX/AX 直至无问题 |
| 精简仓库中的智能体指令、技能和文档 | `/w9-rules-to-tests` | 将可强制执行的规则转成自动化检查，通过盲法消融评估决定保留哪些文本 |
| 寻找项目中可能提升 10 倍的地方 | `/w9-find-10x` | 每次从项目相关的方向中选择一项，或自行填写 |
| 以 rsync 般的简洁标准审视与打磨软件 | `/w9-rsync-simple` | 从目的、架构、设计、实现与使用五个维度追求极致简单 |
| 遵循产品视觉、交互、文案与产品哲学准则 | `/w9-product-craft`（自动触发） | 设计/开发/审校界面、交互、文案、Demo 与 Onboarding 时自动生效，亦可手动召唤 |
| 配置 W9Stack 各角色模型与推理预算 | `/w9-setup` | 写入跨宿主通用的 `~/.agents/w9stack-models.yaml` |
| 复盘刚结束的会话/线程，面向业务项目与本机环境（非 W9Stack 源码演进）沉淀硬防线与执行提速 | `/w9-learn [复盘重点或线程 ID]` | L0→L4 五层防线漏斗 + 执行性能四维审计 → 人工审批 → 项目入库或本机零污染落盘并正反实测 |
| 复盘当前会话/历史线程提出 W9Stack 改进建议，或新增组件 | `/w9-evolve [复盘要求或线程 ID]` | 多视角只读挖掘 → 7 条准绳过滤出分级建议表 → 用户勾选拍板 → 落盘校验同步 |
| UI/UX 精修循环 / 软件测试循环 | `/w9-mode`（自动路由对应 Playbook） | 详见 `../w9-mode/playbooks/`（UI/UX 循环见 `software-uiux.md`，测试循环见 `software-testing.md`） |
| 科研全流程（Stage 0–8 从启动到可提交初稿 + 返修回环） | `/w9-mode`（唯一科研主干 `paper-pipeline`） | 按第一性原理九阶段推进（先侦察后立项、先协议与 Kill-Test 再全量复核、先证据后大纲、图表先行与实渲染模拟审稿封包），兼容三大范式（A/B/C1–C3）与 LaTeX/DOCX/MD 全载体，配 4 份细则手册（`../w9-mode/references/paper-pipeline/`）；关键分歧经 3–128 席跨厂商投票自主定案（子代理换模须用户显式授权） |

---

## 3. 容易混淆的选型边界

- **`/w9-mode` vs 直接调用单项 Skill**：单点专项任务（如只做一次加载抖动治理）可直接调用 `/w9-optimize-loading`；综合或跨阶段任务建议走 `/w9-mode`，由它统一串联原则、Playbook 与子技能。
- **`/w9-better-100x` vs `/w9-swarm` vs `/w9-multi-agent-review`**：
  - `/w9-better-100x` 强在**跨项目/论文/方案的四维许愿透镜发散诊断 + 事前 99.9% 对齐 + 端到端高杠杆交付**（支持纯诊断/单维点菜，且内置按复杂度自主调用 3–128 个合规子代理协同）；
  - `/w9-swarm` 专注**任务目标已明确时的弹性多子代理并发执行引擎**（按复杂度自主拆解 3–128 个、写隔离防冲突与主线程集成实测，遵循 `../w9-mode/references/model-routing.md`）；启动弹窗可选协同策略（自动判断 / 分治并行 / 同题赛马）与验收门禁（纯并行 / **交付门禁**搭配 `/w9-multi-agent-review`，Swarm 包 Review：保持目标驱动做完即停，集成实测后过 3–128 席全票盲审）；
  - `/w9-multi-agent-review` 强在**原子单元小步推进 + 按情况自主选派 3–128 个跨厂商模型独立只读盲审全票 `PASS` 门禁**；启动可选单线串行，或**多线**搭配 `/w9-swarm` 并行切片（Review 包 Swarm：每片独立快照与盲审，默认跑满停止条件/100 项）。
  - 三者可自然串联：先 `/w9-better-100x` 对齐定案 → 复杂实施阶段联动 `/w9-swarm` 并行提速 → 高风险收敛阶段走 `/w9-multi-agent-review` 逐项盲审。
- **`/w9-learn` vs `/w9-evolve` vs `/w9-rules-to-tests`**：
  - `/w9-learn` 面向**当前业务项目与本机执行环境**：从刚结束的会话/线程增量挖掘质量漏洞与执行耗时/返工瓶颈，按 L0→L4 硬防线优先与双落点隔离模式（项目入库 / 本机零污染）沉淀并正反实测；
  - `/w9-evolve` 面向 **`W9Stack` 框架源码本身**：仅当提炼出跨项目通用方法论或需修订 W9Stack 自身 Skill / Playbook / Principle / 脚本时调用；
  - `/w9-rules-to-tests` 面向**存量巨型规则/文档库的全量瘦身**：做全库盘点、自动化替换与盲法消融评估删减。
- **`/w9-autopilot` vs `/w9-evolve`**：前者用于**面向业务/生活重复工作造独立长期运行的自动巡航 Bot**（独立 Project + SOP + 定时/Webhook）；后者用于**迭代 W9Stack 本身的 Skill / Playbook / Principle**。
- **W9Stack vs 本机原版 `pstack`**：两者平行共存、互不取代。W9Stack 聚焦个人双主线核心闭环；当需要深挖大型遗留代码机制、追踪历史设计动机或单独跑 `blast-radius` 时，可按 [`../w9-mode/references/external-skills-map.md`](../w9-mode/references/external-skills-map.md) 直接调用共存技能。

---

## 4. 常见问题排查

| 现象 | 处理建议 |
| :--- | :--- |
| 同步脚本报 `auto_skills != 14` | 检查新增的 W9Stack Skill 是否遗漏 `disable-model-invocation: true`（或未在 `stack.json` 声明 `auto_invoke: true`），运行 `python3 scripts/validate.py` 定位 |
| 跨 Mac 同步出现断链 | 禁止手动在 `~/.agents/skills/` 建绝对路径软链；统一用 `python3 scripts/install.py` 实体同步 |
| 子代理报模型不可用或耗时异常 | 运行 `/w9-setup` 刷新 `~/.agents/w9stack-models.yaml`，并确认未配置 `fable 5.2` |
| 想知道如何新增下一个自研 Skill | 运行 `python3 scripts/new_component.py skill <name> --summary "..."`，或直接调用 `/w9-evolve` |

---

## 5. 回复要求

先给直接答案，再附至多 1 个可直接复制发送的示例命令代码块，并给出对应文档路径。保持简短，除非用户要求展开完整地图。
