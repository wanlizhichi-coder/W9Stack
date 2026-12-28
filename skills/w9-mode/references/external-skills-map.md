# W9Stack 外部与共生技能协作地图

`W9Stack` 与本机已有的第三方 Skill 及原版 `pstack` **平行共存、互不取代**。本表说明在不同场景下可以按需联动的外部技能；如果运行环境未安装对应技能，直接采用等价的原生工具与内置步骤即可，不得阻塞主流程。

---

## 1. W9Stack 核心自研技能（第一优先级）

| 技能 | 定位 | 典型触发时机 |
| :--- | :--- | :--- |
| `../w9-better-100x/SKILL.md` | 代码任务普通/Super 双模式（四维透镜 + 9 项 100x 目标，非代码直走普通模式）+ 极致尽调 + 99.9% 对齐 + 按复杂度自主调度 3–128 个合规子代理交付/纯诊断 | 项目/论文/方案突破瓶颈、极简减法、属性测试防线、不变量证伪或高杠杆攻坚 |
| `../w9-swarm/SKILL.md` | 弹性多子代理并发协同（自主调度 3–128 个、禁 `fable 5.2`、契约与写隔离；启动可选协同策略「自动/分治并行/同题赛马」与验收门禁「纯并行/交付门禁·搭配 `w9-multi-agent-review`」） | 跨模块并行开发、大仓库广度尽调、多方案竞赛与多波次复杂任务 |
| `../w9-multi-agent-review/SKILL.md` | 原子单元改动 + 按情况自主选派 3–128 个跨厂商子代理中立盲审全票 `PASS` | 高可信迭代、多轮连续精细打磨、严格门禁 |
| `../w9-optimize-loading/SKILL.md` | 慢速连接禁缓存下双端加载与交互布局偏移排查与根因修复 | 前端页面加载跳动、交互位移、表格数字与等尺寸骨架治理 |
| `../w9-interrupt-ui/SKILL.md` | 界面动画与交互组件中途打断、快速连点排查及根因修复 | 弹窗/抽屉/菜单/Tab 动效中途跳变、重播、吞点击与退场阻塞治理 |
| `../w9-motion-continuity/SKILL.md` | 跨端共享元素连续过渡动画改造专项（先扫描 Top 10 确认再逐条实施） | Web/桌面/iOS/Android/鸿蒙/Flutter 生硬切页、卡片展开、胶囊切换与列表重排改造 |
| `../w9-autopilot/SKILL.md` | 访谈式单职责自动化 Bot 设计、试跑与定时/Webhook 托管 | 重复工作自动化、长期巡检、事件响应 Bot 落地与升级 |
| `../w9-state-breaker/SKILL.md` | 隐式状态机路径击穿检查器、循环修 bug、强化检查器并同步提升 UX/DX/AX（每轮先同步 `main`） | 复杂有状态应用稳定性压测、隐式状态机穷举排查与零问题收敛 |
| `../w9-rules-to-tests/SKILL.md` | 规则转测试与盲法消融评估 | 精简仓库中的指令、技能和文档 |
| `../w9-find-10x/SKILL.md` | 寻找 10 倍提升的机会 | 针对当前项目选择一个提升方向 |
| `../w9-rsync-simple/SKILL.md` | 以 rsync 般的简洁标准审视与打磨软件 | 从目的、架构、设计、实现与使用五个维度化繁为简 |
| `../w9-product-craft/SKILL.md` | 产品视觉、交互、文案与哲学准则（自动触发） | 设计、开发或审校用户界面、交互流程、产品文案、Demo 与 Onboarding |

---

## 2. 共生原版 `pstack` 精选技能（按需借力）

当本机保留了原版 `pstack` 时，以下只读或专项叶子技能可直接按需调用：

| 场景 | 可联动原版技能 | 降级替代方案（未安装时） |
| :--- | :--- | :--- |
| 深挖复杂子系统的真实运行路径与分层归属 | `how` | 主代理直接检索源码入口与调用链并给文件行号证据 |
| 追溯历史设计动机与数值/决策来源 | `why` | 查阅 `git log`/`git blame`、ADR 与相关提交记录 |
| 证明小改动未波及外部调用方 | `blast-radius` | 全局引用检索 + 边界回归测试验证 |
| 清理文档或说明中的 AI 腔与套话 | `unslop` | 按 `w9-mode` 回复规范自查去套话、改短句 |
| 性能基准数据可信度核验 | `benchmark-checklist` | 核查冷/热缓存、样本量、方差与变量隔离 |

---

## 3. 前端、UI 审美与自动化验证技能

| 场景 | 推荐共生技能 | 说明 |
| :--- | :--- | :--- |
| 产品界面设计、审计、动效与无障碍打磨 | `impeccable` | 适合 Web/产品 UI 系统级精修 |
| Playwright 自动化测试、截图与日志采集 | `webapp-testing` | 宿主内置浏览器不满足 CDP/弱网/录屏时首选 |
| 系统架构与数据库 Schema 设计评审 | `architecture-designer` / `database-schema-designer` | 复杂后端建表与边界设计前辅助把关 |

---

## 4. 科研计算、论文写作与出版级制图技能

| 场景 | 推荐共生技能 | 说明 |
| :--- | :--- | :--- |
| Nature/Science/IEEE 出版级多子图可视化 | `scientific-visualization` | 色盲安全配色、矢量导出与视觉自检 |
| 学术流程图 / 社科框架图 / PRISMA 流程图 | `draw-academic-algorithm-flowcharts` / `draw-humanities-social-science-frameworks` / `draw-prisma-study-selection-flow-diagrams` | 可编辑矢量源图 + 300 PPI 高清输出 |
| 科研机理图设计与复刻（draw.io/PPT） | `design-scientific-figure` / `recreate-scientific-figure` / `audit-scientific-figure` | 从简报设计或逐面板复刻并做视觉评审 |
| 中英文论文与审稿回复润色（守证据边界） | `academic-human-polish` / `humanizer-academic-zh` / `nature-polishing` | 严格保真原始数据与边界，不夸大结论 |
| 学位论文 DOCX 样式统一与 Zotero 引文管理 | `unify-thesis-docx-styles` / `manage-zotero-docx-citations` / `nature-paper2word` | 语义样式规范、原生公式、三线表与引文域刷新 |
| 文献检索、引文真实性核验与投稿前审计 | `research-lit` / `nature-ref-verifier` / `citation-audit` / `paper-claim-audit` / `pre-submission-reviewer` | 逐条交叉核验文献元数据与正文中数字/主张一致性，提前做严苛模拟审稿 |
