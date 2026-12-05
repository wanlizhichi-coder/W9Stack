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
| 项目/论文/方案深度体检、打破局部微调、对齐至 99.9% 再高杠杆交付 | `/w9-better-100x <目标或仅诊断/指定透镜>` | 内置五维许愿杠杆透镜（100x 跃升 / 50% 减法 / 红队破洞 / 无限时间重审 / Top 1% 打磨），支持完整交付或纯诊断/单维点菜，弹性调度不限个数非 `fable` 子代理 |
| 任务复杂跨模块，希望主线程弹性调度不限个数子代理并行提效 | `/w9-swarm <任务目标与范围>` | 按复杂度主动派发 1~N 个非 `fable 5.2`/`fable` 子代理，契约先行、写隔离并发与主线程集成实测 |
| 按原子单元小步推进，每步选派 3–5 个跨厂商模型全票盲审 PASS | `/w9-multi-agent-review <范围与停止条件>` | 按复杂度动态选 3–5 席盲审，支持自动提交或人工终审，禁 `fable`，默认 100 项优化 |
| 排查网站 Slow 3G 禁缓存下的 CLS 与交互抖动 | `/w9-optimize-loading <页面或地址>` | 双端视口先录屏 → `PerformanceObserver` → 根因修复 → 复测 |
| 把一项重复工作访谈设计并托管成独立自动巡航 Bot | `/w9-autopilot <想甩手的工作或目标>` | 厘清 Goal/Process → 挖隐性规则与反馈闭环 → 独立 Project 试跑 + 定时/Webhook |
| 配置 W9Stack 各角色模型与推理预算 | `/w9-setup` | 写入跨宿主通用的 `~/.agents/w9stack-models.yaml` |
| 复盘当前会话/历史线程提出 W9Stack 改进建议，或新增组件 | `/w9-evolve [复盘要求或线程 ID]` | 多视角只读挖掘 → 7 条准绳过滤出分级建议表 → 用户勾选拍板 → 落盘校验同步 |
| 新功能开发 / Bug 根因修复 / UI 精修 | `/w9-mode`（自动路由对应 Playbook） | 详见 `../w9-mode/playbooks/` |
| 科研全流程（Stage 0–8 从启动到可提交初稿 + 返修回环） | `/w9-mode`（唯一科研主干 `research-pipeline`） | 按第一性原理九阶段推进（先侦察后立项、先协议与 Kill-Test 再全量复核、先证据后大纲、图表先行与实渲染模拟审稿封包），兼容三大范式（A/B/C1–C3）与 LaTeX/DOCX/MD 全载体，配 4 份细则手册（`../w9-mode/references/research-pipeline/`）；关键分歧经 3–5 席跨厂商投票自主定案（子代理换模须用户显式授权） |

---

## 3. 容易混淆的选型边界

- **`/w9-mode` vs 直接调用单项 Skill**：单点专项任务（如只做一次加载抖动治理）可直接调用 `/w9-optimize-loading`；综合或跨阶段任务建议走 `/w9-mode`，由它统一串联原则、Playbook 与子技能。
- **`/w9-better-100x` vs `/w9-swarm` vs `/w9-multi-agent-review`**：
  - `/w9-better-100x` 强在**跨项目/论文/方案的五维许愿透镜发散诊断 + 事前 99.9% 对齐 + 端到端高杠杆交付**（支持纯诊断/单维点菜，且内置按复杂度主动调用不限个数非 `fable` 子代理协同）；
  - `/w9-swarm` 专注**任务目标已明确时的弹性多子代理并发执行引擎**（按复杂度动态拆解、不限个数、跨厂商异构路由、写隔离防冲突与主线程集成实测，严禁 `fable 5.2` 及所有 `fable`）；
  - `/w9-multi-agent-review` 强在**原子单元小步推进 + 按情况动态选派 3–5 个跨厂商模型独立只读盲审全票 `PASS` 门禁**。
  - 三者可自然串联：先 `/w9-better-100x` 对齐定案 → 复杂实施阶段联动 `/w9-swarm` 并行提速 → 高风险收敛阶段走 `/w9-multi-agent-review` 逐项盲审。
- **`/w9-autopilot` vs `/w9-evolve`**：前者用于**面向业务/生活重复工作造独立长期运行的自动巡航 Bot**（独立 Project + SOP + 定时/Webhook）；后者用于**迭代 W9Stack 本身的 Skill / Playbook / Principle**。
- **W9Stack vs 本机原版 `pstack`**：两者平行共存、互不取代。W9Stack 聚焦个人双主线核心闭环；当需要深挖大型遗留代码机制、追踪历史设计动机或单独跑 `blast-radius` 时，可按 [`../w9-mode/references/external-skills-map.md`](../w9-mode/references/external-skills-map.md) 直接调用共存技能。

---

## 4. 常见问题排查

| 现象 | 处理建议 |
| :--- | :--- |
| 同步脚本报 `auto_skills != 13` | 检查新增的 W9Stack Skill 是否遗漏了 `disable-model-invocation: true`，运行 `python3 scripts/validate.py` 定位 |
| 跨 Mac 同步出现断链 | 禁止手动在 `~/.agents/skills/` 建绝对路径软链；统一用 `python3 scripts/install.py` 实体同步 |
| 子代理报模型不可用或耗时异常 | 运行 `/w9-setup` 刷新 `~/.agents/w9stack-models.yaml`，并确认未配置任何 `fable` 模型 |
| 想知道如何新增下一个自研 Skill | 运行 `python3 scripts/new_component.py skill <name> --summary "..."`，或直接调用 `/w9-evolve` |

---

## 5. 回复要求

先给直接答案，再附至多 1 个可直接复制发送的示例命令代码块，并给出对应文档路径。保持简短，除非用户要求展开完整地图。
