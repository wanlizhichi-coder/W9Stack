# Playbook: 科研全自动流水线（Paper Pipeline · v2）

- **主线**：科研计算与论文支持（**W9Stack 科研主线唯一 Playbook**，覆盖从研究启动到可提交初稿的全自动闭环，并承接投稿后返修回环）
- **适用范围**：中英文期刊论文、顶会论文、学位论文与系统综述；兼容 **三大研究范式（范式 A 预测/实验型理工实证；范式 B 纯理论与数学证明；范式 C 细分为 C1 系统综述/Meta、C2 固定队列统计推断、C3 质性研究）**；**默认用 Microsoft Word 制作 DOCX**，按约定支持 LaTeX、Markdown 和多格式交付；支持任意阶段断点切入。
- **核心联动**：
  - 弹性多子代理并发编排：[`../../w9-swarm/SKILL.md`](../../w9-swarm/SKILL.md)（本流水线内模型失败替换授权受下述容错边界约束，不自动继承）
  - 多模型路由与禁 `fable 5.2` 红线：[`../references/model-routing.md`](../references/model-routing.md)
  - 模拟审稿与高风险门禁：[`../../w9-multi-agent-review/SKILL.md`](../../w9-multi-agent-review/SKILL.md)
  - 四维许愿杠杆体检：[`../../w9-better-100x/references/wishful-lenses.md`](../../w9-better-100x/references/wishful-lenses.md)
  - 实战后逐阶段反哺演进：[`../../w9-evolve/SKILL.md`](../../w9-evolve/SKILL.md)
- **必读原则**：`evidence-boundary`、`clean-replay-reproducibility`、`fix-root-causes`、`model-the-domain`、`wishful-leverage-lenses`、`prove-it-works`、`cross-provider-blind-review`
- **4 份配套操作手册（执行细则单一真源，按阶段按需加载，避免重复复制）**：
  - 状态机、目录隔离、双轨切入、跨厂商投票与容错熔断：[`../references/paper-pipeline/automation-protocols.md`](../references/paper-pipeline/automation-protocols.md)
  - 阶段细则与模板（上 · Stage 0–4 发现到探针）：[`../references/paper-pipeline/stages-discovery-to-pilot.md`](../references/paper-pipeline/stages-discovery-to-pilot.md)
  - 阶段细则与模板（下 · Stage 5–8 证据到初稿与返修）：[`../references/paper-pipeline/stages-evidence-to-draft.md`](../references/paper-pipeline/stages-evidence-to-draft.md)
  - 领域范式、全载体工程规范与外部技能降级地图：[`../references/paper-pipeline/domain-and-format-adapters.md`](../references/paper-pipeline/domain-and-format-adapters.md)

---

## 一、第一性原理顺序重构与回环拓扑

传统“课题→调研→设计→大纲→实验→初稿”在线性执行中存在撞车、p-hacking 与先射箭后画靶 4 大陷阱，本流水线重排为 **Stage 0 – Stage 8 九阶段拓扑**：
1. **先侦察前沿，再冻结课题（Stage 1 → 2）**：先按时间倒序精读真实文献摸清 SOTA 失效边界，再反推可证伪 RQ。
2. **先立协议 + 最小探针证伪，再全量生产（Stage 3 → 4 → 5）**：先锁死分范式评估口径与访问/暴露锁，再用低成本 **Pilot & Kill-Test** 主动尝试推翻自己，扛不住立刻止损。
3. **先全量产出并独立复核真实证据，再定叙事大纲（Stage 5 → 6）**：先经独立 `verify` / `clean-replay` 冻结 `Claim-to-Evidence Ledger` 与性质标签，再反推大纲、图表蓝图与符号表。
4. **图表先行 + 逆向起草 + 实渲染对抗审稿（Stage 7 → 8）**：先产出版级图表并目视核验，再按「结果 → 方法/理论 → 引言 → 相关工作/局限 → 摘要标题」逆向起草，最后经四维体检、3–128 席盲审、匿名合规修订与终版重渲染只读封包。

```text
主链（所有任务均从 Stage 0 进入，按 automation-protocols.md 第三节双轨路由）：
Stage 0 启动盘点与双轨路由 → Stage 1 前沿侦察（≥100 篇倒序）→ Stage 2 假设冻结与立项
  → Stage 3 方案与分范式协议冻结 → Stage 4 最小探针与 Kill-Test（止损阀）
  → Stage 5 全量证据生产与独立复核 → Stage 6 主张冻结与多 Skill 协同蓝图
  → Stage 7 图表先行、逆向起草与数字引文双审计 → Stage 8 实渲染、3–128 席盲审与零改动封包
  → [FIRST_DRAFT_READY] ──(收到审稿意见)──→ Revision Loop（返修回环）

显式科学回环边（均记入 PIPELINE_STATE.md，单条回环上限 2 次；级联失效见 automation-protocols.md §3.2）：
- Stage 2 ──(合格候选为 0 / 全部撞车)────────────────→ Stage 1
- Stage 4 ──(Engineer：仅白名单实现/数值/收敛修复，不动假设/协议/阈值)──→ Stage 4（单协议 ≤2 / 同假设 ≤3 / 全局 ≤4 轮）
- Stage 4 ──(变核心假设 / 切备选)────────────────────→ Stage 2 → 3 → 4（必重过）
- Stage 4 ──(不动假设仅改方法/剪枝/证明/筛选)────────→ Stage 3 → 4（追加 Amendment 重测）
- Stage 5 ──(硬缺陷/复核未过禁行，或投票回流/负向消融回剪)→ 改假设走 2→3→4→5；改协议/回剪走 3→(按需4)→5
- Stage 6 ──(证据缺口不足以成文)─────────────────────→ 改假设 2→3→4→5；改协议 3→(4)→5；补跑 5→6
- Stage 8 / Revision Loop ──(整改分流，含方法迭代/缺陷修复)→ 补证据 5→6→7→8（改假设必过 2→3→4，改协议过 3）；
                                                       主张/标签/符号变动 6→7→8；纯文本/图表/引文 7→8；
                                                       纯元数据/零内容版式微调重跑 Stage 8 步骤 5
```

---

## 二、全自动自治引擎核心红线（细则见 `automation-protocols.md`）

在已对齐目标与授权边界内端到端自动推进，严格守住 4 条底线：

1. **统一入口、双轨切入与性质标签不可伪造**（详见 [`automation-protocols.md`](../references/paper-pipeline/automation-protocols.md) 第二–三节）：
   - 所有任务必经 **Stage 0** 初始化 `PIPELINE_STATE.md` 与 `00_intake_spec.md`：**路径 1（新建/本链续跑）**从最早未通过或已失效阶段恢复；**路径 2（外部成熟材料）**先补齐缺失文献基线、执行防泄漏审计与 Stage 5 独立复核（不倒跑 Stage 2 投票或伪造 Stage 4 探针，暴露硬缺陷则回 Stage 3 修正）再按成熟度进入 Stage 6/7/8 或 Revision Loop；**本链原生返修**须逐件验证投稿文件 SHA-256、冻结账本 SHA-256 与绑定关系三项 100% 匹配。
   - **按主张核验**：用户指定一个主范式安排流程，混合型论文按每条主张的证据类型分别执行下列规则，理论证明与实验结果不得相互代替。**性质标签**：范式 A / C1 / C2 按不可变首次访问事件与分时点资格快照严格区分 `Confirmatory`（预注册且日志可证未提前暴露）与 `Exploratory`（事后修订、日志缺失或已暴露数据；C1 按逐研究暴露单独剥离，不连坐未暴露子集）；范式 B 标 `Deductive / Verified`；范式 C3 标 `Interpretive`。
2. **关键分歧走 3–128 席跨厂商独立投票，但严守客观禁区**（详见 [`automation-protocols.md`](../references/paper-pipeline/automation-protocols.md) 第四节）：
   - 选题择优、互斥路线、证伪回环与叙事分歧由 3–128 个（至少 3 个、最多 128 个，自主判断）跨提供方（GPT / Gemini / Claude，遵循 `../references/model-routing.md` 禁 `fable 5.2`）只读子代理独立投票；发题前冻结静态先验编号 `A < B < ...`，按「首轮严格过半 → 至多 1 轮 2 强决选 → 预冻结编号升序终裁」确定性落锤。
   - **严禁投票的硬禁区**：研究题目/主题、目标出口、研究范式/子类型**必由用户指定**；匿名模式、出口规定的篇幅限制、伦理批件/豁免证明、受限数据使用授权及实证真伪**必凭官方规范、真实文件或独立核验查证**。
   - **需求变更**：分别记录官方硬规、用户硬性要求、用户偏好和执行默认项。用户新增要求只变更明确涉及的条目。不得自行放宽门槛、改变计数口径或改写校验器使结果过关。
3. **不内置容错换模授权 + 有界预算 + 硬熔断边界**（详见 [`automation-protocols.md`](../references/paper-pipeline/automation-protocols.md) 第五节）：
   - **`paper-pipeline` 本身不内置容错换模授权**，其内部联动的 `/w9-swarm`、`/w9-multi-agent-review` 与方案投票均不自动继承换模授权；默认子代理失败/超时时先 `task_cancel` 清理并保留原模型、错误原因与进展后暂停上报，仅在用户显式授权容错（`fault_tolerance_authorized: true`）时才按梯度换合规模型接力并标注“替代模型结果”。
   - 预算上限：同类工程报错自愈 **3 次**、Stage 4 `Engineer` 白名单修调（单协议 **2 轮** / 同假设累计 **3 轮** / 全局 **4 轮**，与报错自愈互斥且回环不重置累计上限）、单条科学回环 **2 次**、Stage 8 模拟审稿 **2 轮**、已授权执行/评审切片换模 **2 次**、投票补席 **1 次**（法定门槛 `≥3` 有效票且 `≥2` 厂商）。仅在硬要求无法兼顾或验收缺少必要的用户信息、缺失用户定位项/伦理或数据批件/外部凭据、未授权子代理失败、耗尽预算、源数据不可修复硬伤或涉及不可逆对外操作时暂停落盘并交付阻塞诊断报告。
4. **学术诚信与证据底线**：严格遵循 `evidence-boundary` 与 `clean-replay-reproducibility`，绝不捏造数据/文献、隐藏泄漏或把 `Exploratory`/`Interpretive` 拔高为 `Confirmatory`。

---

## 三、九阶段 + 返修执行契约路由表

执行每一阶段前，**完整读取右侧对应的操作手册章节**，核对相应模板、分范式表格与检查清单。

同时执行 [自动化协议](../references/paper-pipeline/automation-protocols.md) 第三节 §3.3–3.4。需求、稿件和受审文件的变更须追溯到有效版本。**S1 需求、S2 算例、S3 引文、S4 格式与版本、S5 交付包** 是五项检查编号，与阶段编号独立。由 Agent 在目标论文项目按适用条件生成并运行脚本，无法自动裁定的内容须由 Agent 实读或实测复核。

| 阶段 | 核心硬要求与动作要点 | 必落盘产物 | 出口门禁（PASS 条件） | 详细操作手册 |
| :--- | :--- | :--- | :--- | :--- |
| **Stage 0** 启动盘点与路由 | 盘点资产并拆解既有方案，锁定题目/出口/主范式和需求来源，试验目标格式与编辑器；核验匿名、篇幅、伦理与数据授权；按双轨规则判定恢复起点 | `PIPELINE_STATE.md`、`00_intake_spec.md`、`requirements/v1.json` | 工具链可达、需求基线冻结并过 S1（受伦理/数据授权约束步骤须批件齐备）、双轨路由锁定 | [`stages-discovery-to-pilot.md`](../references/paper-pipeline/stages-discovery-to-pilot.md) Stage 0 |
| **Stage 1** 前沿侦察 | 围绕主题按 **「近 1 年 → 近 2 年 → 近 3 年 → ……」时间倒序**并发检索精读去重后 **≥100 篇**真实论文（客观不足须附穷尽日志确认，严禁编造）；S3 逐条核对书目、附件与关键转述的原文位置；提炼 2–4 个结构性 Gap；可选从精读库筛建目标期刊同领域同范式独立对标池 | `01_landscape_matrix.md`、`refs.bib` | 倒序完成 ≥100 篇真实精读、元数据 100% 溯源、≥1 个有文献背书的真缺口 | [`stages-discovery-to-pilot.md`](../references/paper-pipeline/stages-discovery-to-pilot.md) Stage 1 |
| **Stage 2** 假设与立项 | 构造 2–4 个可证伪候选，逐项对照最近工作、筛查可行性并尝试反例；按合格数确定性定案（0 回 Stage 1；1 免投票直立并记无备选；≥2 经 3–128 席高推理投票定唯一主/备选）；版本化追加立项书 | `02_hypothesis_charter.md` | RQ 与核心假设可证伪、差异化有文献背书、具备明确支持/证伪双边判据 | [`stages-discovery-to-pilot.md`](../references/paper-pipeline/stages-discovery-to-pilot.md) Stage 2 |
| **Stage 3** 方案与协议 | 完成方法/理论/研究设计；按主范式与逐项核验计划冻结协议轨、评估与复核标准、方法↔执行绑定及 Stage 4 三档判据；适用时（范式 A 算法/多模块）预定模块消融、非劣效边界 $\delta$、最小有意义增益 $\Delta$、双门取舍与缺陷修复硬豁免、登记 `Protocol Amendment Log` 与访问/暴露锁 | `03_method_and_protocol.md` | 设计无泄漏与循环论证、与立项书一致、Stage 4/5 核验标准与 `PIPELINE_STATE.md` 冻结快照已落盘 | [`stages-discovery-to-pilot.md`](../references/paper-pipeline/stages-discovery-to-pilot.md) Stage 3 |
| **Stage 4** 探针与 Kill-Test | 按范式与协议轨执行最小隔离探针（`pilot/`）+ 对抗证伪，按 `Good / Engineer / Bad` 三档分流（`Engineer` 仅限硬白名单内有界修调且只追加留痕）；算法模块在开发集做等预算精简对照，简化版非劣效/持平即优先简化；全路径结束前强制补记表 A/B 暴露快照；`Bad` 时严禁硬推或改阈值，经投票正式回环 Stage 2 或 Stage 3 | `experiments/pilot/`（或 `proofs`/`synthesis/pilot/`）、`04_pilot_killtest_report.md` | 达 Stage 3 冻结阈值、Kill-Test 全部过关、协议轨隔离与结束暴露快照登记完成 | [`stages-discovery-to-pilot.md`](../references/paper-pipeline/stages-discovery-to-pilot.md) Stage 4 |
| **Stage 5** 全量证据与复核 | 物理隔离四类产物（`measured`/`baseline_repro`/`external_published`/`simulation_calibration`）；写隔离并发全量生产；按主张独立 `verify` 与 `clean-replay` 并前置核验冻结方法条款与实际执行工件一致，逐表查可比性，执行适用的 S2，登记 S5 复现依赖与 SHA-256 清单；范式 A 负/零贡献消融模块须在 Stage 6 降调或经 Stage 3 升版回剪（复用已暴露数据一律 `Exploratory`） | `experiments/full/`（或 `proofs`/`synthesis/full/`）、`scripts/verify.*`、`05_raw_evidence_bundle.md` | **严格 1→2→3 优先序**：①硬缺陷/复核未过禁行回 Stage 3；②复核通过但未达支持判据须投票回流或降调；③零硬伤+全复核通过+达支持判据直放 | [`stages-evidence-to-draft.md`](../references/paper-pipeline/stages-evidence-to-draft.md) Stage 5 |
| **Stage 6** 主张冻结与蓝图 | 冻结 `Claim-to-Evidence Ledger`（支撑态 + 四类性质标签，`Partially Supported` 须降调至 100% `Supported`，`Unsupported` 剔除出核心贡献）；**自动扫描本机已安装叙事/写作 skills 并经 `/w9-swarm` 多 skill 协同定大纲**（零命中走目标期刊近期范文降级）；可选对照 Stage 1 同行对标池预诊贡献强度、证据深度与叙事差距；保留主张边界与核验索引，按 S1 规划篇幅、图表与全局符号 | `06_claim_evidence_ledger.md`、`06_paper_blueprint.md` | 保留核心贡献 100% `Supported` 且带合法性质标签、多 skill 协同大纲/图表蓝图/符号表全部冻结 | [`stages-evidence-to-draft.md`](../references/paper-pipeline/stages-evidence-to-draft.md) Stage 6 |
| **Stage 7** 图表与成文 | 脚本由正式产物渲染出版级图表并**逐张目视核验**；沿用 Stage 6 叙事规范按逆向顺序分章起草并由主线程统稿，按约定制作各载体；核对改写语义、数字、引文及「正文方法/公式/操作化 ↔ Stage 5 冻结执行产物」一致性，按六个维度审校并执行适用的 S1–S4 | `figures/`、`manuscript/`、`07_claim_citation_audit.md` | 章节完整、符号全局统一、数字/标签/方法执行一致性偏差为 `0`、引文 100% 真实、图表目视过关、改写及六维问题已逐项核对 | [`stages-evidence-to-draft.md`](../references/paper-pipeline/stages-evidence-to-draft.md) Stage 7 |
| **Stage 8** 验收与封包 | 严格按 5 步不可颠倒顺序：①初次编译/渲染基线（默认 **Microsoft Word**）→ ②四维体检与保真去 AI 腔 → ③按同一受审版本完成六维复核、方法执行一致性复查与 3–128 席跨厂商模拟审稿（至少 3 席、最多 128 席自主判断，上限 2 轮，全票关闭全部 Fatal/Major；范式 A 方法迭代须达冻结增益判据否则回滚至合格在位者，缺陷/泄漏修复无条件取代旧结果不得回滚），盲审独立提交后可选追加「目标期刊同行对标与竞争力评估」（不计入盲审投票、不因概率自动加轮、缺池跳过、严控未公开稿件外发）→ ④匿名模式与合规声明修订 → ⑤终版完整重编译/重渲染、目视、需求逐项验收、只读元数据终检与适用的 S1–S5，冻结 `submission_binding`（绝不擅自投稿） | `08_first_draft.{docx,pdf,md}`、`08_mock_review_and_qa.md`、`PIPELINE_STATE.md` | 终版重渲染目视零硬伤、硬性要求与适用必检项通过、只读元数据零泄漏且此后零改动、模拟审稿全票关闭 Fatal/Major | [`stages-evidence-to-draft.md`](../references/paper-pipeline/stages-evidence-to-draft.md) Stage 8 |
| **Revision Loop** 期刊返修 | 逐件核验投稿哈希、账本哈希与 `submission_binding`（不符按路径 2 重建基线）；建逐条审稿意见账本做残酷诚实核查（无法改变的局限诚实降调）；按变动影响分流回 `2/3/5/6/7`（方法调整适用 Stage 8 同等增益判据与缺陷修复硬豁免），同步审计修订稿与回复信的数字/引文及方法执行一致性并过 Stage 8 模拟二审与终版零改动封包 | `rebuttal/reviewer_comment_ledger.md`、`rebuttal/response_to_reviewers.*`、新版 `08_first_draft.*` | 逐条意见诚实闭环、修订稿与回复信数字/引文/方法执行一致性 0 偏差、模拟二审全票关闭且终检后零改动 | [`stages-evidence-to-draft.md`](../references/paper-pipeline/stages-evidence-to-draft.md) 延伸回环 |

---

## 四、按需适配与外部技能零依赖降级

- **五大研究范式适配器（A / B / C1 / C2 / C3）**、**三大载体（Word DOCX 默认用 Microsoft Word / LaTeX / Markdown）工程规范与只读元数据检查**，以及**全阶段可选外部共生技能的零依赖内建降级方案**，统一查阅单一真源手册：[`../references/paper-pipeline/domain-and-format-adapters.md`](../references/paper-pipeline/domain-and-format-adapters.md)（外部技能全局地图见 [`../references/external-skills-map.md`](../references/external-skills-map.md)）。
