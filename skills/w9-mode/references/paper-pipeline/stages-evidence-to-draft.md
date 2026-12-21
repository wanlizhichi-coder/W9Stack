# 科研流水线阶段操作手册（下）：Stage 5 – Stage 8 与投稿返修（证据到初稿）

- **单一真源（SSOT）声明**：本手册隶属于 [`../../playbooks/paper-pipeline.md`](../../playbooks/paper-pipeline.md)，并与状态机与投票规范 [`automation-protocols.md`](automation-protocols.md) 配套使用；任何流程口径、验证标签、级联失效、投票与容错边界冲突一律以主干 Playbook 为准。
- **关联规范**：
  - 状态机、目录隔离、双轨切入、投票与硬暂停契约：[`automation-protocols.md`](automation-protocols.md)
  - 多模型路由与禁 `fable 5.2` 红线：[`../model-routing.md`](../model-routing.md)
  - 弹性多子代理编排：[`../../../w9-swarm/SKILL.md`](../../../w9-swarm/SKILL.md)
  - 跨厂商盲审门禁：[`../../../w9-multi-agent-review/SKILL.md`](../../../w9-multi-agent-review/SKILL.md)
  - 四维许愿杠杆体检：[`../../../w9-better-100x/references/wishful-lenses.md`](../../../w9-better-100x/references/wishful-lenses.md)
  - 核心原则：[`../../principles/evidence-boundary.md`](../../principles/evidence-boundary.md)、[`../../principles/clean-replay-reproducibility.md`](../../principles/clean-replay-reproducibility.md)、[`../../principles/wishful-leverage-lenses.md`](../../principles/wishful-leverage-lenses.md)、[`../../principles/prove-it-works.md`](../../principles/prove-it-works.md)、[`../../principles/cross-provider-blind-review.md`](../../principles/cross-provider-blind-review.md)

---

## Stage 5：全量证据生产与独立复核（`05_raw_evidence_bundle.md`）

### 1. 取数前置门禁与四类产物物理隔离
- **合规与访问锁核验**：
  1. 若任务涉及受伦理批件或受限数据使用授权约束的原始数据，须先确认 `00_intake_spec.md` 中有效证明文件已核验放行，严禁无授权读取；
  2. 范式 **A / C1 / C2** 的访问锁与快照按“取数/重放前全量快照 + 真实首次访问记事件”两步执行：
     - **正式取数/重放前（按当前协议版本 `vK` 与全部拟用 `Resource ID` / `Study ID` 逐项无条件执行）**：核查 `PIPELINE_STATE.md`（格式见 [`automation-protocols.md`](automation-protocols.md) 第二节 Schema）中 `§3.1 / §3.2` 表 A 首次访问阶段与表 B 最新 `Snapshot UTC` 判定行，并为每个拟用 ID 追加一条 Stage 5 取数前资格快照——若日志可核验为 `UNACCESSED`，**或表 A 唯一首次访问属于同一协议版本 `vK` 的正式阶段（`formal_eval(vK)` / `formal_extraction(vK)` 且晚于 `T_vK`、非 `pre_freeze`/试筛期）**，则对 `vK` 保留 `Confirmatory Eligible = true`（确保同版本 `clean-replay` 重放不会误降级）；凡 `pre_freeze`、任一版本 `pilot`/`pilot_screening`、早于 `T_vK` 的旧版正式访问，或日志缺失的 `UNKNOWN` 条目，均明确记为 `Confirmatory Eligible = false`；
     - **正式取数/提取执行时（仅表 A 写入取决于真实首次访问）**：仅当正式评测（`formal_eval(vK)`）或正式提取（`formal_extraction(vK)`）**真实首次**访问表 A 尚无记录且日志可核验的资源或研究时，向表 A 追加唯一一条不可变首次访问事件（严禁对表 A 已有记录重复建行），并同步向表 B 追加该 ID 的正式访问时点快照（此前 `UNACCESSED` 且正式访问晚于 `T_vK` 者保持 `vK` 的 `Confirmatory Eligible = true`）。
- **四类产物物理隔离（严格对齐 [`automation-protocols.md`](automation-protocols.md) 第一节）**：
  - `experiments/full/measured/`（真实实测主产物）、`baseline_repro/`（原始基线复现）、`external_published/`（外部公开对照数值档案及出处）、`simulation_calibration/`（模拟校准产物）；
  - 严禁将 `experiments/pilot/`、`smoke` 或模拟结果混入正式主证据目录。
- **弹性并发全量生产**：按互不重叠的实验组、消融切片、定理/引理模块、文献筛选与编码切片或统计模型任务，联动 [`../../../w9-swarm/SKILL.md`](../../../w9-swarm/SKILL.md) 按复杂度自主派发 **3–128 个（至少 3 个、最多 128 个）**合规子代理（严格写隔离；模型红线与容错授权遵循 [`../model-routing.md`](../model-routing.md) 与 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1；异质长耗时切片须登记独立停滞预算，禁套 180 秒短波次公式）。
- **复现信息（S5）**。同步登记原始输入与来源、代码和环境版本、依赖、平台与硬件、种子、运行命令、输出及其哈希。明确可随包分发的材料、受限依赖与可独立重跑范围。

### 2. 分范式对称独立 `verify` 与等价 `clean-replay` 清单

| 范式 / 子类型 | 独立 `verify` 与等价 `clean-replay` 执行要求 | 必存复核产物 |
| :--- | :--- | :--- |
| **范式 A · 实证实验** | 编写独立 `scripts/verify.*` 从原始运行产物独立重算全部主/次指标、消融对比与统计显著性检验；在干净空输出目录跑通 `clean-replay`（大算力训练至少对聚合、评测与统计校验阶段完整重放）；校验无折内/跨时间泄漏 | `experiments/full/`、`scripts/verify.*`、全产物 SHA-256 清单 |
| **范式 B · 纯理论证明（`Deductive`）** | 派发独立只读复核子代理（或形式化 `proof-checker` / Lean / 独立 SymPy 符号计算脚本），**从公理与全部引理到完整主定理逐行独立重证、确认零跳步与零隐含未证假设**；对全部数值/符号边界特例在干净环境重跑确认一致 | `proofs/full/`、独立逐行证明核验记录、边界特例重跑日志与 SHA-256 清单 |
| **范式 C1 · 系统综述 / Meta** | 在干净环境独立重跑完整数据库检索式、PRISMA 纳排计数与双代理抽取抽检；**若含 Meta 分析，还须编写独立 `scripts/verify.*` 从逐研究原始提取值独立重算全部合并效应量、置信区间与异质性统计量（$I^2$/$\tau^2$/$Q$）并跑通 `clean-replay`**。无论是否含 Meta 分析，存在协议冻结前/试筛期暴露或 `UNKNOWN` 研究时，均严格依据 `PIPELINE_STATE.md` §3.2 表 B 逐研究最新快照分流：① 预注册有效且剩余 `Confirmatory Eligible == true` 的未暴露研究足以独立验证/合并 → 分开产出并报告“仅未暴露研究支持的 `Confirmatory` 综合/合并结果”与“含暴露/`UNKNOWN` 条目的全量/敏感性 `Exploratory` 结果”；② 无有效预注册、全部研究均已暴露/`UNKNOWN`，或剩余未暴露研究不足以独立验证/合并 → 显式记录“无合格未暴露验证集合 / 无法估计”并仅报告 `Exploratory` 结果 | `synthesis/full/`、PRISMA 与抽取复核日志、Meta `scripts/verify.*`（如有）与 SHA-256 清单 |
| **范式 C2 · 固定队列推断** | 在干净环境独立重跑完整数据清洗、主统计模型、稳健性检验、异质性检验与缺失值敏感性分析脚本；核验主分析对象、协变量与 `03_method_and_protocol.md` 100% 一致且无隐藏事后删样 | `synthesis/full/`、`scripts/verify.*`、主/稳健性复核输出与 SHA-256 清单 |
| **范式 C3 · 质性研究（`Interpretive`）** | 独立复核全量双审编码一致率（$\kappa$）、分歧仲裁记录、编码本迭代轨迹与**原始证据来源三角映射账本**（每条核心主题可回溯至具体原始访谈/文献/观察编号及反例核查记录） | `synthesis/full/`、全量编码一致率与三角互证审计日志、SHA-256 清单 |

**逐项复核**。按 Stage 3 计划把定理、算法、算例和实测结果列成独立检查项，记录失败与反例。混合论文中每项只据对应证据裁定，不能以主范式的整体通过覆盖未验部分。

- **证明**。核对命题量词、前提、推导方向、等号条件和退化端点。归纳证明须覆盖基例、递推的合法范围与终止边界。抽样计算或符号特例不能证明一般命题。
- **算法与算例（S2）**。以小规模穷举或独立实现对照伪代码、约束、目标值和边界情形，不复用被测核心函数生成预期答案。固定算例与反例逐一复算，分别报告覆盖率与正确性。现稿未生成时先以冻结方案为准，成稿后重建应检清单。
- **对照表**。逐表核对实际计算预算、分组构成、重复次数与基线改动，从原始记录复核独立样本量、指标分母、方向、聚合顺序、效应量及适用的不确定性。区分独立样本与重复运行，核查分层、混杂、失败与超时的处理。报告计时范围、分辨率与可测下限，低于下限不得记成零耗时或用作加速比分母。逐行区分原样复现、适配实现与外部报告值，列明预算或条件差异。不可比的行不得直接排名或宣称优势。
- **方法↔实现前置一致性核验**。在 Stage 5 同步对照 `03_method_and_protocol.md` 冻结方法条款与产出正式证据的实际代码/脚本/配置/证明/编码本（登记工件路径、版本/SHA-256、关键公式项/超参/折内预处理/统计模型/停止条件/随机种子，并录入下方 `Verify Check` 表）；任何适用项偏离冻结方法或为 `UNVERIFIED` 均触发下方第一优先级硬缺陷禁行，禁止以结果可复现或退出码为 `0` 掩盖实现偏差（范式 B/C3 无可执行脚本时仅代码侧标 `N/A` 并说明理由，不跳过证明链或编码本核验）。
- **Stage 5 负向消融处置（仅范式 A 算法/多模块方案，混合论文按主张适用）**。若冻结消融矩阵暴露某声称贡献模块呈负/零贡献，**严禁静默保留，亦严禁在同协议 `vK` 下静默删改重跑**：须在两条合规路径中择一——① 不改协议、不重跑测试集，将完整负向消融写入下方 §4 并在 Stage 6 账本如实剔除/降调该模块独立贡献（保住既有 `Confirmatory` 完整性）；② 确需回剪重跑时，按 [`automation-protocols.md`](automation-protocols.md) §3.2 回退 **Stage 3** 追加 `Protocol Amendment Log`、协议升版 `vK→v(K+1)`、重过 **Stage 4**、失效 Stage 5–8 并计入 `S5→S3→S5_or_S4` 上限（≤2 次），凡在 `formal_eval(vK)` 之后复用已暴露最终测试集者一律切为 `Exploratory`（欲保留 `Confirmatory` 须使用此前从未检视的独立新数据），所有负向消融与被剪除模块完整追加留痕于 §4。


### 3. `05_raw_evidence_bundle.md` 标准化模板与三路门禁分流

```markdown
# 05_raw_evidence_bundle

## 1. 证据绑定上下文
- charter_version: `vJ`
- protocol_version: `vK`
- active_protocol_track: Confirmatory | Exploratory | Deductive | Interpretive   # 与 PIPELINE_STATE.md 枚举一致；混合论文在下方逐条登记核验方法与资格，C1 分层详见第 3 节
- verification_command_or_method: `<scripts/verify.* 命令 或 独立证明/编码复核方式>`
- clean_replay_status: `PASS` | `FAIL` | `UNVERIFIED`（注明重放范围）

## 2. 正式证据与 SHA-256 校验清单（仅收录正式隔离目录，不含 pilot）
| Evidence ID | Category (`measured` / `baseline_repro` / `external_published` / `simulation_calibration` / `proof` / `synthesis`) | Artifact Path | SHA-256 | Verify Check ID | Nature Eligibility (`Confirmatory` / `Exploratory` / `Deductive / Verified` / `Interpretive`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `E-01` | `<category>` | `<path>` | `<sha256>` | `CHK-01` | `<nature>` |

| Verify Check ID | 主张或表、式、例 ID | 独立核验方法与范围 | 预期与容差 | 实测或反例 | 状态与证据路径 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| CHK-01 | <位置与版本> | <方法与命令> | <判据> | <结果> | <状态、报告与哈希> |

## 3. C1 分层综合 / Meta 核验摘要（仅范式 C1 填写，其余范式填 N/A）
- confirmatory_unexposed_pool: `<未暴露研究数量、非 Meta 综合结论，或 Meta 合并效应量/CI/I²/τ²/Q；无合格集合时填 "无合格未暴露验证集合 / 无法估计">`
- exploratory_full_or_sensitivity_pool: `<全量/敏感性研究数量、非 Meta 综合结论，或 Meta 合并效应量/CI/I²/τ²/Q>`

## 4. 误差 / 失败案例与反例记录
- `<如实记录典型失败案例、负向子组、边界失效或异常点，严禁隐藏>`

## 5. Stage 5 出口门禁裁决
- gate_verdict: `PASS_TO_STAGE_6` | `BLOCKED_HARD_DEFECT` | `NOT_SUPPORTED_OR_INCONCLUSIVE` | `PAUSED_UNFIXABLE_SOURCE_DEFECT`
- vote_id_if_not_supported: `<V-xx 或 N/A>`
- routing_decision: `<见下方三路完备分流规则>`
```

按以下**严格优先且互斥完备的顺序（1 → 2 → 3）**执行 Stage 5 出口裁决，覆盖全部可能结果并防止未达标情形绕过强制投票：
1. **第一优先级 · 硬缺陷与复核未过禁行分支（`BLOCKED_HARD_DEFECT` / `PAUSED_UNFIXABLE_SOURCE_DEFECT`）**：先核查是否存在数据泄漏、证明致命漏洞、数值违背数学不等式，**或任一证据未通过对应范式独立 `verify` / 等价 `clean-replay` / Stage 3 冻结核验标准（如复核不一致、$\kappa$ 未达阈值、证明存在非致命跳步或隐含未证假设、应检项为 `FAIL` 或 `UNVERIFIED`）** → 任一触发即**严禁放行进入 Stage 6**；可修复时按 [`automation-protocols.md`](automation-protocols.md) 第三节 §3.2 回退 **Stage 3**（改核心假设先回 **Stage 2** 并必重过 **Stage 4**；不动假设但触及划分/样本口径/核心方法/Stage 4 标准同样须重过 **Stage 4**）再重跑 Stage 5；属不可消除的源数据硬伤时立即记录反证并触发 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.3 #5 熔断上报。
2. **第二优先级 · 未达支持判据分流分支（`NOT_SUPPORTED_OR_INCONCLUSIVE`）**：全部证据均通过对应范式独立复核、等价 `clean-replay` 与 Stage 3 冻结核验标准且零泄漏/零硬缺陷，再对照 `02_hypothesis_charter.md` 核查核心假设——凡**未完全满足支持判据**的全部情形（包括核心假设被真实证伪、仅部分成立，或因检验功效不足/置信区间同时跨越支持与证伪阈值而呈**证据不足 / `Inconclusive`**），**严禁跳过投票直接放行**，必须按 [`automation-protocols.md`](automation-protocols.md) 第四节发起 **3–128 席（至少 3 席、最多 128 席，自主判断）跨厂商投票** 择一（单条回环边上限 2 次）：
   - 按根因回流上游：变更核心假设走 **`Stage 2 → Stage 3 → Stage 4 → Stage 5`**（强制重过 Stage 4，记入 `S5->S2->S3->S4->S5`）；不改核心假设但需修订协议、扩大样本量或补充验证一律走 **`Stage 3`（登记 `Protocol Amendment` 并升版协议 `vK → v(K+1)`；触及划分/样本口径/核心方法/Stage 4 标准须重过 `Stage 4`）`→ Stage 5`**（记入 `S5->S3->S5_or_S4`；A/C1/C2 严守 `Exploratory` 或此前未检视独立新数据分界，B 登记 `Deductive` 修订，C3 登记 `Interpretive` 理论/编码本修订）；
   - 放行进入 **Stage 6**，基于已验证的真实阴性、部分或不确定结果诚实收窄主张并合规降调。
3. **第三优先级 · 直接放行（`PASS_TO_STAGE_6`）**：仅当同时满足“零硬缺陷、全部证据通过对应范式独立 `verify` / 等价 `clean-replay` 与 Stage 3 冻结核验标准、且完全满足 `02_hypothesis_charter.md` 支持判据”时，直接放行进入 **Stage 6**。

---

## Stage 6：主张冻结与叙事蓝图（`06_claim_evidence_ledger.md` & `06_paper_blueprint.md`）

**核心铁律：先锁定真实证据账本，再由证据反推论文大纲**。严禁在后文提出账本之外的无依据声称，亦严禁把 `Exploratory` 或 `Interpretive` 结论写成 `Confirmatory` 因果或普遍断言。

### 1. `06_claim_evidence_ledger.md` 标准化模板

```markdown
# 06_claim_evidence_ledger

- bound_evidence_bundle_sha256: `<05_raw_evidence_bundle.md 的 SHA-256>`
- frozen_utc: `<YYYY-MM-DDTHH:MM:SSZ>`

| Claim ID | 初始主张表述 | 支撑态 (`Supported` / `Partially Supported` / `Unsupported`) | 性质标签 (`Confirmatory` / `Exploratory` / `Deductive / Verified` / `Interpretive`) | 绑定证据 ID 与复核索引 | 降调/收窄后的最终核准表述（仅 100% Supported 者留作核心贡献） | 论文归属 (`Core Contribution` / `Limitations or Negative Results` / `Excluded`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `C-01` | `<claim>` | `Supported` | `Confirmatory` | `E-01 / CHK-01` | `<exact wording>` | `Core Contribution` |
| `C-02` | `<claim>` | `Partially Supported` | `Exploratory` | `E-02 / CHK-02` | `<限定条件并标明探索性的精确表述，经核实 100% Supported>` | `Core Contribution` |
| `C-03` | `<claim>` | `Unsupported` | `Exploratory` | `E-03 / CHK-03` | `<如实披露阴性/不成立结果>` | `Limitations or Negative Results` |

| Claim ID | 对应 RQ | 适用范围、前提与例外 | 比较基线、分母、单位与限定语 | 核验方法与状态（回指 CHK） | 不能推出的结论 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| C-01 | <编号> | <人群、参数域等> | <按适用项> | <方法、状态、CHK ID> | <推断边界> |
```

- **定标校验规则**：
  - `Partially Supported` 必须先收窄适用范围或降调为探索性，**直至降调后的精确表述被绑定证据 100% `Supported`** 方可保留；
  - `Unsupported` 一律剔除出核心贡献，必要时如实转入 Limitations / 阴性结果讨论；
  - 复合主张拆分编号，四类性质标签按各自证据承接 Stage 3/5 资格锁（A/C1/C2 仅允许 `Confirmatory` 或 `Exploratory`；B 标注 `Deductive / Verified`；C3 标注 `Interpretive`）。
  - 多个因素同时变化，只报告组合差异。单模块归因必须有隔离该模块的对照支持。任一主张、方法或证据变动都需按 [自动化协议](automation-protocols.md) §3.2–3.3 复核受影响条目。

### 2. `06_paper_blueprint.md` 标准化模板（多 Skill 协同叙事定案 + 大纲 + 图表蓝图 + 全局符号/术语表）

- **目标期刊叙事 Skill 自动搜索与 `/w9-swarm` 多 Skill 协同定案流程**：
  1. 依据 `00_intake_spec.md` 锁定的 `target_venue`、学科领域与范式，**自动扫描本机已安装的 skills 目录**（如 `~/.agents/skills/*/SKILL.md` 的 `name`/`description`），筛选所有相关的目标期刊/领域叙事与学术写作 skill；
  2. 联动 [`../../../w9-swarm/SKILL.md`](../../../w9-swarm/SKILL.md) 按复杂度自主并行派发 **3–128 个（至少 3 个、最多 128 个）**合规只读子代理（容错授权遵循 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1），**各子代理分别读入并应用不同的匹配 skill 或细分视角**，严格在 `06_claim_evidence_ledger.md` 约束内独立给出目标期刊叙事主轴、章节节奏、摘要/引言策略与图表编排提案；
  3. 主线程汇总各 skill 视角提案的共识并融合定案；若存在互斥叙事主轴或重大结构分歧，按 [`automation-protocols.md`](automation-protocols.md) 第四节发起 3–128 席（至少 3 席、最多 128 席，自主判断）跨厂商投票拍板；
  4. 若本机零匹配到相关叙事/写作 skill，自动降级为抽样该目标期刊近 1–2 年 3–5 篇已发表范文提炼叙事惯例并入账；**所有叙事定案均严禁突破证据账本与性质标签边界**；
  5. **同行对标差距预诊（可选）**：若 Stage 1 已建立目标期刊同行对标池，定大纲与图表蓝图时同步对照代表性录用论文，识别**贡献强度、证据深度与叙事结构**的差距并记入蓝图（如暴露实质证据缺口须走下方证据缺口回环，严禁为追平同行而夸大主张或拔高 `Exploratory`/`Interpretive` 标签）。

```markdown
# 06_paper_blueprint

## 0. 目标期刊叙事 Skill 自动检索与 `/w9-swarm` 多 Skill 协同定案
- target_venue: `<来自 00_intake_spec.md>`
- discovered_installed_skills: `[<自动扫描命中的已安装 skill 列表，零命中则填 [] 并走近期范文降级>]`
- swarm_skill_proposals:
  - `<子代理 1 / skill-A>`: `<该 skill 视角下的叙事骨架、引言节奏与图表编排提案摘要>`
  - `<子代理 2 / skill-B>`: `<该 skill 视角下的叙事骨架、引言节奏与图表编排提案摘要>`
- synthesized_narrative_decision: `<主线程融合共识（或投票 V-ID 裁决）后的最终期刊叙事方案，及 Stage 7 沿用的写作 skill 清单>`
- peer_benchmark_gap_notes: `<可选：对照 Stage 1 目标期刊对标池识别的贡献强度、证据深度与叙事结构差距；无对标池填 N/A>`

## 1. 证据驱动论文结构大纲（受 00_intake_spec.md 各项适用需求约束）
| 章节 | 服务的 Claim ID | 核心逻辑递进（每段目标） | 目标篇幅占比 / 字数 | 主文 / 附录分流 |
| :--- | :--- | :--- | :--- | :--- |
| `1. Introduction` | `C-01, C-02` | `<痛点 → Gap → 方法直觉 → 严格闭环的贡献列表>` | `<如 1.2 页>` | 主文 |
| `...` | `...` | `...` | `...` | `...` |

- requirements_plan: <逐条需求 ID → 对应章节、图表、公式、参考文献、格式或交付文件 → 预算与预检方法 → 余量或缺口>
- length_budget: <按每种计数口径汇总，含计入的图表、公式、参考文献与补充材料，核对上下限>


## 2. 冻结图表蓝图（Figure / Table Plan）
| 图/表编号 | 类型与用途 | 绑定 Stage 5 证据 ID 与源文件路径 | 生成脚本路径 | 独立可读要点（脱正文可读） | 主文 / 附录 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Fig. 1` | `<机制/架构图 或 主结果图>` | `E-01 (<path>)` | `scripts/plot_fig1.py` | `<坐标轴/单位/误差棒/核心结论>` | 主文 |
| `Table 1` | `<主对照三线表>` | `E-01, E-02 (<path>)` | `scripts/make_table1.py` | `<指标方向↑↓、最佳加粗、统计显著性标记>` | 主文 |

## 3. 全局统一符号与术语表（Notation & Terminology Table）
| 符号 / 术语 | 唯一数学或操作化定义 | 维度 / 单位 / 取值域 | 标准中文 / 英文表达 | 禁用混用别名 |
| :--- | :--- | :--- | :--- | :--- |
| `$\theta$` | `<唯一定义>` | `$\mathbb{R}^d$` | `<中 / 英>` | `<如禁混用 w / \phi>` |
```

- **叙事分歧与证据缺口回环**：
  - 叙事主轴或主次图表取舍存在分歧 → 按 [`automation-protocols.md`](automation-protocols.md) 第四节发起 3–128 席（至少 3 席、最多 128 席，自主判断）跨厂商投票；
  - 审计后**发现关键证据缺口**，或剔除/降调后剩余核心贡献不足以成文 → 经 3–128 席（至少 3 席、最多 128 席，自主判断）跨厂商投票选择回流 **Stage 5** 补跑缺失验证（变更核心假设必走 `Stage 2→3→4→5`；新增/修订协议或亚组/终点先过 `Stage 3` 登记 `Protocol Amendment` 并按需重过 `Stage 4`），或回退 `Stage 2→3→4` 调整课题与方法；单条回环边耗尽上限（2 次）仍不足支撑则按 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.3 #5 熔断上报。

### 3. Stage 6 出口门禁核验
- [ ] 保留的每条核心贡献 100% 对应已复核且经合规定调的 `Supported` 证据条目，并显式标明四类性质标签之一；
- [ ] 已完成本机已安装目标期刊/领域相关叙事与写作 skill 自动检索，并通过 `/w9-swarm` 派发不同 skill 视角子代理共同确定最终叙事方案（零匹配时已走目标期刊近期范文降级，且未突破证据账本）；
- [ ] `06_paper_blueprint.md` 的章节大纲、图表蓝图与全局符号/术语表全部冻结，且S1 已确认各项硬要求可同时满足。超出预算先重排结构，禁止靠删除必要前提或改计数范围达标。

---

## Stage 7：图表先行与模块化成文（`figures/`、`manuscript/`、`07_claim_citation_audit.md`）

### 1. 出版级图表先行与目视核验清单
所有主图、消融图、机制/架构图、PRISMA 流程图与三线表必须由脚本直接从 Stage 5 冻结正式产物渲染（严禁手工估算或引用 `pilot` 目录），并**逐张实际查看渲染图**确认全部通过后再撰写正文引用：
- [ ] 色盲安全配色（如 Okabe–Ito / Viridis / 科研高对比调色板），灰度打印仍可区分；
- [ ] 矢量导出（PDF/SVG）或 ≥300 DPI 高清栅格，字号与线宽缩放至双栏/单栏真实版面后清晰不重叠；
- [ ] 按图表类型满足对应专属规范：
  - **定量/统计结果图**（折线、柱状、散点、森林、消融图等）：坐标轴标题、物理或统计单位、图例与样本量 $n$ 齐全；**按冻结分析方案涉及统计估计或分组汇总时**须标明误差棒/不确定性区间定义（SD / SE / 95% CI），原始观测散点图等按冻结方案标明不适用；
  - **机制/架构图与 PRISMA 流程图**：模块层级清晰、输入输出流向与箭头无交叉歧义，PRISMA 各阶段筛选节点计数 $n$ 与源数据 100% 一致；
  - **三线表**：表头单位与样本量清晰；**按冻结方案属方法/模型对照或假设检验表时**须标明指标方向（`↑`/`↓`）、最佳值加粗规则与统计显著性标注，描述性样本特征表等按冻结方案标明不适用；
- [ ] 图注与表注脱离正文即可独立读懂，图内数值与 Stage 5 `verify` 输出 0 偏差。

### 2. 证据驱动逆向起草与 `/w9-swarm` 并发写隔离契约
严格按以下逆向顺序成文，从根源防止引言许诺超过后文证据：
1. **结果与分析 / 定理证明**（紧贴已过目视的图表与 `06_claim_evidence_ledger.md`）；
2. **方法 / 理论 / 研究设计**（严格锁定 `06_paper_blueprint.md` 符号与术语表）；
3. **引言**（逐条贡献与性质标签口径和后文 100% 闭环）；
4. **相关工作、讨论与局限性**（如实披露阴性/部分结果与 `Exploratory`/`Interpretive` 边界）；
5. **摘要与标题**（浓缩已核准核心贡献，零超证据夸大）。

> **多子代理并发起草写隔离规则**：按复杂度联动 [`../../../w9-swarm/SKILL.md`](../../../w9-swarm/SKILL.md) 自主派发 **3–128 个（至少 3 个、最多 128 个）**合规写入子代理时，所有子代理共享只读冻结上下文（`06_claim_evidence_ledger.md`、`06_paper_blueprint.md` 含 Stage 6 共同确定的期刊叙事方案与配套写作 skill 规范、`refs.bib` 与已验图表清单），并强制绑定**互不重叠的章节源文件白名单**（如 `sec_results.*`、`sec_method.*`、`sec_related.*`）；严禁因迎合期刊叙事风格而突破证据账本或性质标签；模型红线与容错授权遵循 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1；全部章节落盘后由**主线程亲自统稿**，消除术语漂移、统一文风与交叉引用编号（默认输出规范语义样式的 Word `.docx`，含原生 OMML 公式、学术三线表与 Zotero 引文域，指定对象按 [载体手册](domain-and-format-adapters.md) 第二节验收）。

### 3. `07_claim_citation_audit.md` 零造假双审计模板

```markdown
# 07_claim_citation_audit

## A. 数字、统计量与性质标签 100% 回溯核验表
| 稿件位置（文件/章节/图表） | 稿件陈述数值 / 公式 / 主张要点 | 对应 Ledger Claim ID & Verify 索引 | 实测真值与性质标签 | 偏差 / 越界检查 (`MATCH` / `MISMATCH`) |
| :--- | :--- | :--- | :--- | :--- |
| `Abstract L12` | `<数值与口径>` | `C-01 / E-01 / CHK-01` | `<真值 + Confirmatory>` | `MATCH` |
| `Table 1 Row 2` | `<数值>` | `C-02 / E-02 / CHK-02` | `<真值 + Exploratory>` | `MATCH` |

## B. 引文真实元数据与引用语境核验表
| 正文位置 | CiteKey | `refs.bib` 真实元数据校验（作者/年/标题/卷期页码/DOI） | 原文真实立场核对（无错误归因/歪曲） | 状态 (`VERIFIED` / `FIX_REQUIRED`) |
| :--- | :--- | :--- | :--- | :--- |
| `Intro L18` | `@key2025` | `PASS (DOI 核实)` | `<原文定位、适用条件、核对结果>` | `VERIFIED` |

## C. 改写前后语义对照（每条受影响的主张一行）
| Claim ID | 旧版原句与位置 | 新版表述与位置 | 原始证据定位 | 差异与成因（原有 / 本轮引入） | 裁决与修正 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| <ID> | <版本、原句> | <版本、新句> | <原文、证明或结果> | <变化及影响> | <保留、修正或回流> |

## D. 六维审校与审计汇总
- editorial_findings: <维度、原句与位置、问题、证据、建议替换文本或具体修法、复核状态>
- question_map: <RQ → 方法 → 结果及位置 → 明确回答与限制 → 摘要和结论位置>
- checks: <S1–S4 本版检查结果与报告索引>
- numeric_and_label_deviation_count: `0`
- unverified_or_misattributed_citation_count: `0`
- method_execution_mismatch_count: `0`
- all_figures_visually_inspected: `true`

## E. 方法/公式/操作化 ↔ Stage 5 冻结执行产物一致性核验（必填；客观事实核验，禁投票替代）
| 稿件位置（公式/伪代码/方法/操作化） | 冻结条款 ID | Stage 5 冻结执行工件（路径与 SHA-256） | 实测实现/参数/规则核对（含 N/A 理由） | 差异类型（无 / 正文笔误 / 实现偏离 / 协议越界） | 状态（`MATCH` / `MISMATCH` / `UNVERIFIED` / `N/A`） | 确定性路由 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Method §3.2 Eq.(4)` | `M-01` | `scripts/model.py (<sha256>)` | `<损失项/系数/超参/折内预处理/种子/停止条件核对>` | `无` | `MATCH` | `-` |
```

**方法↔执行一致性审计规则（不新增 S6，直接并入 `07_claim_citation_audit.md` E 节）**。由非撰稿主线程的独立只读视角对照 Stage 5 冻结版本核验正文（含补充材料）中每条核心公式、伪代码步骤、损失/激活、默认超参、预处理/折内划分、统计模型/协变量/缺失处理、随机种子、停止条件、检索/纳排规则或编码本描述与实际执行工件的一致性（可自动断言项接入 S2；禁止以结果复现或退出码替代核验）。五范式映射：A/C2 核对可执行代码与配置；B 核对 `proofs/full/` 证明链及（如有）形式化/符号脚本；C1 核对检索/纳排/Meta 脚本；C3 核对抽样与编码本轨迹（B/C3 无可执行代码时仅代码侧标 `N/A` 并说明理由，不跳过方法一致核验）。**发现 `MISMATCH` 须先判定执行真相再分流**：实现合乎冻结协议仅正文笔误且不改主张/口径 → Stage 7 修文走 `7→8`；修文触及主张/贡献/性质标签 → 走 `6→7→8`；实际代码/脚本偏离冻结协议或含 Bug/泄漏 → 原证据作废，按 [`automation-protocols.md`](automation-protocols.md) §3.2 回流 Stage 5 / Stage 3（触及核心方法/划分/口径/Stage 4 标准必重过 Stage 4），A/C1/C2 复用已暴露评估数据一律转 `Exploratory`（严禁为对齐旧结果倒改正文）。任何方法正文、代码、协议或证据变更均使原 E 节标为 `Invalidated` 并重审。

**语义复核触发条件**。转投、压缩、翻译、大幅润色、段落重排或移入补充材料后，逐一比对旧稿、新稿与原始证据。检查量词、假设、例外、对象范围、比较基线与分母、公式和伪代码的输入、步骤与停止条件，确认主文仍保留理解结论所需的限制与准确指引。原稿已有错误也要修正。仅措辞问题在 Stage 7 处理，主张变动回 6，证据不足回 5，触及协议或假设再按 §3.2 回流。

**按现稿复验**。按 S1 核对需求，S2 从实际稿件重新提取应验算例，S3 用 DOI 等稳定标识与引用句定位变化，避免因编号重排误判。对新增、替换和语境改变的引文重新精读，删除后检查论据是否悬空。按 S4 对照各交付件与源文件。

**六维审校**。Stage 7 统稿时逐维检查，Stage 8 在实际受审版本复查。每个维度单独报告，按 D 节记录原句、证据与可执行修改，无问题也注明检查范围。

| 维度 | 核对要点 |
| :--- | :--- |
| 文本质量 | 重复论述、过度限定、机械过渡与模板化表达，删改后保留事实和必要限定语 |
| 逻辑递进 | 章节衔接、概念引入、论证连贯性、前后矛盾、因果方向与反例 |
| 参考文献 | 真实性、归属、原文立场与适用条件，检查引用堆叠、过度引用及正文与文末的对应关系 |
| 学术规范 | 术语统一、方法完整性、参数依据、数据来源、统计单位、检验假设及复现细节 |
| 语言与排版 | 语法、特殊字符与数学符号、图表编号与可读性、交叉引用与实际渲染 |
| 研究问题与回答 | 引言中每个 RQ 对照方法、结果和明确回答。阴性、不确定或未解决项如实列出，核对摘要、正文与结论的范围和强度 |


### 4. Stage 7 出口门禁核验
- [ ] 全部章节完整，全局符号与术语与 `06_paper_blueprint.md` 100% 统一；
- [ ] 改写差异已裁定，六维审校与 RQ 对照表已完成，适用的 S1–S4 检查均有本版证据。
- [ ] `07_claim_citation_audit.md` 确认数字与性质标签回溯偏差为 `0`、方法/公式/操作化 ↔ 冻结执行产物一致性偏差为 `0`（E 节无 `MISMATCH` 或 `UNVERIFIED`）、全部引文 100% 真实准确、所有图表已目视过关。

---

## Stage 8：实渲染验收、对抗审稿与初稿封包（`08_mock_review_and_qa.md` & `08_first_draft.*`）

严格按以下 **5 步不可颠倒顺序** 执行，确保最终交付文件在全部修订完成后通过终版重渲染与零改动只读终检：

### 步骤 1：初次编译 / 渲染基线检查（默认 Word DOCX + Microsoft Word 软件，兼顾其他载体）
- **Word DOCX（默认载体）**：默认调用本机 **Microsoft Word 软件** 核查语义样式层级、约定公式对象（默认 OMML）、三线表排版、刷新 Zotero 引文域并导出渲染检查（不默认使用 LibreOffice 等替代品近似渲染）；
- **LaTeX**：跑通完整编译链（含参考文献编译），确认零编译报错、零 `??` 未解析交叉引用/引文；
- **Markdown**：执行实际渲染预览，核查数学公式语法、表格对齐、图片嵌入与全部相对链接零断链。

### 步骤 2：四维许愿体检与保真去 AI 腔
- 按 [`../../../w9-better-100x/references/wishful-lenses.md`](../../../w9-better-100x/references/wishful-lenses.md) 与 [`../../principles/wishful-leverage-lenses.md`](../../principles/wishful-leverage-lenses.md) 执行精修：删减冗余铺垫与重复图表（L2）、将历史踩坑与审稿硬伤固化为自动化一致性/防泄漏校验（L3）、抽检并证明或证伪关键隐式不变量与假设边界（L4）；
- 清除机械过渡词与 AI 套话，**严禁篡改原始事实、更改统计结论，或将 `Exploratory` / `Interpretive` 拔高为 `Confirmatory`**。
- 对本轮及转投、缩稿等涉及的主张按 Stage 7 重做语义对照与适用检查，区分原有缺陷与本轮引入的问题。语言润色、按规定披露 AI 使用和文件元数据清理分别核验，任何一项不能替代另外两项。

### 步骤 3：3–128 席跨厂商对抗性模拟审稿与整改闭环
- **受审版本**。审前冻结主文及附件清单，记录每席实际读取的文件、版本、SHA-256 与覆盖范围。各席独立评同版，合计覆盖 Stage 7 六维。若收到旧稿、错件或文件中途变化，该意见仅作历史记录，按变更范围对新稿重审，严禁拼接跨版通过票。
- **盲审席位角色分工**（联动 [`../../../w9-multi-agent-review/SKILL.md`](../../../w9-multi-agent-review/SKILL.md)，按稿件复杂度与风险自主选派 **3–128 个（至少 3 席、最多 128 席）**跨提供方 GPT / Gemini / Claude 独立只读合规子代理；模型红线与容错授权遵循 [`../model-routing.md`](../model-routing.md) 与 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1）：
  - **席位 1（严苛 Reviewer #2）**：专攻新颖性、核心贡献强度、基线公平性、叙事漏洞与拒稿致命点；
  - **席位 2（方法学 / 防泄漏 / 证明 / 暴露审计员）**：按各主张对应范式（A/B/C1/C2/C3）深挖数据泄漏、暴露资格、证明跳步、统计假设违背或编码一致率缺陷，并复核 `07_claim_citation_audit.md` E 节方法↔执行一致性；
  - **席位 3（数字 / 引文 / 图表 / 性质标签一致性审计员）**：对照 `06_claim_evidence_ledger.md` 与 `07_claim_citation_audit.md`（含 E 节）核查摘要/正文/图表零偏差、方法描述与冻结代码/配置版本绑定一致及性质标签合规；
  - **席位 4–128（高风险或复杂稿件按需自主增补）**：领域细分化专家、可读性/版式审校员及按章节/主张拆分的专项复核席位。
- **问题分级与确定性根因路由**（全部 `Fatal` 与 `Major` 必须整改闭环；整改后须**新建同等规模 3–128 席独立盲审子代理逐席复审，仅当全体席位全票复核确认 Fatal/Major 均已关闭且返回 `PASS` 方可通过**；整改闭环上限 **2 轮**，超限仍有未清零 Fatal/Major 则标为阻塞上报，绝不强行封包）：
  - 需补实验或补证明：变更核心假设走 **`Stage 2 → 3 → 4 → 5 → 6 → 7 → 8`**；不动假设但改协议/新增亚组或终点走 **`Stage 3`（登记 `Protocol Amendment`、遵循探索性/独立新数据分界并按需重过 `Stage 4`）`→ 5 → 6 → 7 → 8`**；不动假设与协议仅补跑验证走 **`Stage 5 → 6 → 7 → 8`**；
  - 需主张收窄、局限降调、性质标签或符号变动：走 **`Stage 6 → 7 → 8`**（同步更新账本、正文/摘要/局限与双审计）；
  - 纯文本、图表版式、数字或引文笔误修正：走 **`Stage 7 → 8`**；
  - 存在重大路径分歧时按 [`automation-protocols.md`](automation-protocols.md) 第四节投票定案；
  - **方法调整的覆盖/回滚判据与缺陷修复硬豁免**（择优门仅限范式 A 算法/多模块方案，其余范式仅继承缺陷修复硬豁免）：审稿触发的方法调整仅限经独立核实的 Fatal/Major 具体缺陷或用户明确批准的增强项（禁由同行对标分位或录用概率自动触发）。非缺陷修复类方法调整须在同划分/同脚本/同预算下经独立 `verify`/`clean-replay` 证明达到 Stage 3 冻结的 $\Delta$ + 校正后显著方可取代**合格在位者**，否则恢复采用合格在位者（追加留痕于 `03_method_and_protocol.md` 与 `05_raw_evidence_bundle.md §4`，严禁删覆新尝试，且不得以“未更优”保留仍未关闭 Fatal/Major 的旧版）；**凡修复数据泄漏、Bug、不公平基线、统计假设违背、协议偏离或污染证据者，无论指标升降一律无条件取代并作废旧结果，严禁回滚**。复用已暴露评估数据一律按 `Exploratory` 处理（保 `Confirmatory` 须此前未检视的独立新数据）。
- 对检查工具自身的边界问题单独记录复现实例、影响与处置。已独立确认不影响现稿、验收口径和结论的工具问题不延长审稿。可能漏掉稿件错误时先补核，再定级。

#### 可选增强：目标期刊同行对标与竞争力评估（Peer-Anchored Benchmarking）

在保持既有门禁独立的前提下，用于回答“本稿件放到目标期刊近期已发表同类论文中处于何种竞争力站位，以及下一轮最高杠杆的改进方向是什么”：

1. **先盲审、后揭晓对标（硬顺序隔离）**：必须先由上述 **3–128 席跨厂商独立盲审**各自提交完整意见与 `PASS`/`FAIL` 裁决，**之后再**运行或揭示同行对标结果，严防对标分位或分数反向影响独立审稿判断。
2. **零依赖内置对标协议（适配范式 A / B / C1 / C2 / C3）**：
   - **独立对标池与篇幅对齐**：复用 Stage 1 独立对标池（或补充核验的目标期刊近 1–2 年、同细分领域、同研究范式的真实已发表论文，建议 5–10 篇；有公开最佳/顶档代表作时可另设可选高标锚点）；严禁用未评审预印本或无关领域论文凑数；将草稿与参考论文统一对齐可读篇幅与文本/图页口径，防篇幅红利。
   - **匿名混排盲审与防泄漏**：脱敏去除稿件与参考论文的作者、单位、期刊页眉页脚、获奖/录用标识、首页元信息与本地路径，随机洗牌为统一匿名编号（如 `Paper_01..Paper_N`），运行 **≥2–3 轮随机置换**抵消位置偏置；对标子代理保持离线无联网检索，模型路由遵循 [`../model-routing.md`](../model-routing.md) 禁 `fable 5.2` 与 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1 容错边界。
   - **六维独立排名（防跨维端水）**：通过相互隔离的分维视角逐项排名，跨学科按各自主范式解释维度含义：
     1) **新颖性（Novelty）**：问题定义、核心机制、理论或视角的新意与非平凡度；
     2) **方法学（Methodology）**：方案设计、理论推导、因果识别或防泄漏严谨度；
     3) **实验与证据充分性（Experiments / Evidence）**：对应范式 A 实证消融与公平对照、B 完整证明与反例边界、C1 检索/Meta 稳健性、C2 队列识别与敏感性分析、C3 双审编码一致率与三角互证饱和度；
     4) **表达清晰度（Clarity）**：逻辑递进、图表独立可读性与符号术语一致性；
     5) **抗致命伤韧性（Veto Resistance）**：是否存在审稿人一票否决级硬伤或核心可信度漏洞；
     6) **综合水平（Overall）**：整体相对站位。
   - **A/B 双向换位对决**：从对标池选取上/中/下分位代表锚点（如第 2 / 第 5 / 第 8 顺位或前/中/后 3 篇），对每组锚点并行执行 **`A vs B` 与 `B vs A` 双向换位正反辩护裁决**（正反两方论证优劣，顺序翻转不一致记平局），消除顺序偏置。
   - **可选最佳/顶档论文对标**：当稿件在标准对标池中处于上游且目标出口有公开最佳/高标论文时，可选追加一次顶档对标寻找突破方向（不修改既有盲审裁决）。
   - **五个必答诊断问题**：对标报告须明确回答——① 我们的论文在目标期刊同类论文中处于什么水平？② 哪些方面已经超过已发表论文？③ 哪些方面明显落后？④ 最可能导致拒稿的三个问题是什么？⑤ 优先做哪三项改进，最有可能提高论文竞争力？
3. **五条使用边界（不可越界）**：
   - **对标结果不计入盲审投票**：相对排名、分位或外部工具分数均不计入 3–128 席盲审投票，亦不替代六维审校与 `07_claim_citation_audit.md`。
   - **不因概率或排名偏低自动增加整改轮次**：严禁根据录用概率或对标分位自动追加改稿循环（防迎合评分器失真）；若选用可选外部工具 `p-accept`（注册见 [`domain-and-format-adapters.md`](domain-and-format-adapters.md) 第三节），须区分标明理想共识过线概率与单次投稿估计及 90% CI，仅作人工投稿辅助参考，跨学科未校准出口严禁套用其默认 25% 录用率制造虚假精确感。
   - **仅经核实的具体缺陷触发阶段回退**：只有经独立核实成立的具体技术、证据或主张缺陷，才按上方确定性根因路由（`2/3/5/6/7→8`）进入整改；其余竞争力增强建议交由用户决策。
   - **无合适参考论文时直接跳过，不降验收标准**：对标池为空、同领域已发表参考不足或用户选择跳过时，如实登记 `SKIPPED` 及原因，**不得降低既有 Stage 8 任何门禁标准**。
   - **未公开稿件严控外发范围**：未公开手稿须严格控制数据去向——外部工具（如 `p-accept`）即使标称离线评审，在配置远程模型后端时仍可能将稿件全文与图页发往远程服务；启动前须核对模型路由与用户保密要求，未经用户明确确认外发通道严禁向外部服务发送未公开稿件。

### 步骤 4：按目标出口匿名模式与合规声明终检修订（置于终版渲染之前）
- 严格依据 `00_intake_spec.md` 凭官方规范查证的 `anonymity_mode` 执行：
  - `double_blind`：彻底脱敏正文、图表、脚注与补充材料中的作者、单位、基金号、致谢、本地路径与非匿名仓库链接；
  - `single_blind` / `open_review` / `thesis_named`：核验真实署名、单位、基金资助编号与致谢完整无误；
- 核查并补齐伦理批件/豁免声明、利益冲突声明、Data & Code Availability 与复现包清单；
- 查明目标出口对 AI 辅助的披露条款，对照实际用途与范围填写。无法确认的事实列为 `UNVERIFIED`，不得推测、虚构或以删除元数据替代声明。
- **步骤 4 改动路由门禁**：若本步增删触及正文结论、主张范围或证据口径 → 必须按步骤 3 路由回流 **`Stage 6 → 7 → 8`**（先更新账本、重跑双审计，再重过盲审）；若触及数字或引文笔误 → 回流 **`Stage 7 → 8`**；若仅为不涉及主张/数字/引文的纯合规声明与匿名化文本补齐 → 直接进入步骤 5。

### 步骤 5：最终交付版完整重编译 / 重渲染、目视与零改动只读终检
1. **完整重编译 / 重渲染**：步骤 1–4 全部定稿冻结后，对实际拟交付的 `08_first_draft.{pdf,docx,md}` 重新执行完整编译/渲染；
2. **全载体目视与篇幅上限验收**：实际查看最终交付版本渲染图——PDF/DOCX 逐页目视零溢出、零裁切、零断页异常与零 `??`；Markdown 渲染预览通篇核验公式、图表、表格与相对链接零断链；三类载体一律核验严格满足 `00_intake_spec.md` 锁定的 `page_word_limit`；
3. **最终封包文件零改动只读终检**：对刚生成的最终交付文件执行**只读元数据/匿名检查**——双盲出口核验最终 PDF 元数据（Author/Creator/Producer/文件路径）、DOCX 核心属性/批注/修订记录，或 Markdown 头部元数据/注释/本地路径，确认零身份泄漏；
   - **逐项验收**。回读最初指令、官方依据及获准变更，按 S1 列出每项现行要求、实测值、证据位置与判定。对最终主文与补充材料重跑适用的 S2–S4 并复查 `07_claim_citation_audit.md` E 节，逐件对照受审哈希并确认最终稿、冻结代码/配置与交付包版本一致。哈希不符时先判 `FAIL`，核实原因并完成相应复验后另记新结果。步骤 4 允许的纯声明、匿名化及步骤 5 纯元数据或零内容版式差异须单列新旧哈希与差异，核实其未改变受审内容并复验合规、渲染和篇幅。原票只对应原版本，其余变化按步骤 3 回流。
   - **交付包复验（S5）**。按用户要求生成交付清单与 SHA-256 校验文件。对实际压缩包逐件核对相对路径、文件集合、版本与哈希。排除缺件、旧稿、无关材料、缓存、中间日志、本机路径与身份泄漏。清单不对自身求哈希，包及清单摘要另存包外。解压到全新空目录，仅用包内材料与明确声明的依赖，禁止回读原工作区。按约定检查代码与依赖、重编译、再生成图表、复算统计量与重跑代码，对照预期及容差，保留命令、结果与错误。
   - **分开报告**文件完整性、代码检查、编译与图表再生成、统计复算、完整实验重跑。未实际完成的层次标 `UNVERIFIED` 并说明影响，禁止用验包或统计复算声称完整复现。是否要求全量重跑以已冻结协议和交付要求为准。
4. **终检异常回流规则**：若发现任何排版、篇幅或元数据问题，清理修正后按变动影响重新走完对应门禁（波及结论/证据口径回 `6→7→8`；波及正文内容/数字/引文回 `7→8`；纯元数据清理或零内容变动版式微调则**完整重跑本步骤 5 全套重编译、目视、篇幅与只读终检**）；
5. **零改动冻结与交接**：确认硬要求及全部适用必检项均通过且**不再对交付文件做任何修改**后，计算最终交付文件 SHA-256，在 `PIPELINE_STATE.md` 的 §2（格式见 [`automation-protocols.md`](automation-protocols.md) 第二节 Schema）登记逐件 `release_manifest` 并冻结 `submission_binding`（同时绑定最终交付文件 SHA-256 与冻结 `06_claim_evidence_ledger.md` SHA-256），更新状态为 `FIRST_DRAFT_READY` 并交付初稿包（**严禁擅自对外提交投稿**）。

### `08_mock_review_and_qa.md` 标准化模板

```markdown
# 08_mock_review_and_qa

## 1. 初次编译/渲染与四维体检摘要
- initial_build_and_render: `PASS`
- wishful_lenses_polish_summary: `<L2 删减项 / L3 自动化防线核查 / L4 隐式假设证明或反例；确认事实与性质标签零篡改>`

## 2. 3–128 席模拟审稿与整改闭环记录（至少 3 席、最多 128 席自主判断，上限 2 轮；须全票复核关闭全部 Fatal/Major）
- reviewed_files_by_seat: <每席文件清单、版本、哈希、六维覆盖与问题记录>
- changes_after_review: <变更范围、前后哈希、差异证据、失效与重验结果>

| Cycle | Reviewers (Models & Roles) | Per-Seat Verdicts (`PASS`/`FAIL`) | Fatal Count | Major Count | Remediation Route (`2/3/5/6/7→8`) | Unanimous Fatal/Major Closure (`true`/`false`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Cycle 1` | `<Seat 1..N>` | `<Seat 1 PASS/FAIL, ...>` | `<n>` | `<m>` | `<routes>` | `false` |
| `Cycle 2` | `<Fresh Seat 1..N>` | `<Seat 1 PASS, ..., Seat N PASS>` | `0` | `0` | `-` | `true`（全票关闭方可进入步骤 4–5 封包） |

## 2.5 目标期刊同行对标与竞争力评估（可选；须在上方盲审独立提交裁决后再揭示，不计入盲审投票）
- benchmark_status: `EXECUTED(builtin | external:p-accept)` | `SKIPPED(<无合适参考论文 / 未公开稿件保密跳过 / 用户跳过>)`
- peer_pool_and_protocol: `<目标出口、同领域同范式已发表篇数 K、随机置换轮次 M、是否含可选顶档锚点、未公开稿件外发合规确认>`
- six_dimension_standing: `<Novelty / Methodology / Experiments-Evidence / Clarity / Veto Resistance / Overall 相对排名与分位；外部 p-accept 如运行须区分标注共识过线概率、单次投稿估计与 90% CI，仅作参考>`
- bidirectional_pairwise_summary: `<对上/中/下分位锚点的 A/B + B/A 双向换位胜/平/负与关键论据>`
- five_diagnostic_questions:
  1. 站位水平：`<我们的论文在目标期刊同类论文中处于什么水平？>`
  2. 领先优势：`<哪些方面已经超过已发表论文？>`
  3. 明显短板：`<哪些方面明显落后？>`
  4. 三大拒稿风险：`<最可能导致拒稿的三个问题是什么？>`
  5. 三大优先改进：`<优先做哪三项改进，最有可能提高论文竞争力？>`
- verified_defects_routed_to_remediation: `<仅列经独立核实并按步骤 3 路由整改的具体缺陷，无则填 none>`

## 3. 匿名模式、合规声明与终版只读封包终检
- anonymity_mode_verified: `double_blind | single_blind | open_review | thesis_named`
- declarations_checked: `Ethics / COI / Data & Code Availability / AI use（适用条款及实际披露位置）`
- final_rerender_visual_qa: `PASS`（全页/全篇目视零硬伤）
- page_word_limit_check: <各口径、范围、实测值、有效上下限和结果>
- requirements_acceptance: <原要求 ID、有效变更、现行要求、实测、证据、状态>
- checks_and_replay: <S1–S5 各自状态、报告索引、复验层次与未验证范围>
- release_manifest: <逐件清单与摘要，交付包摘要如适用>
- readonly_metadata_audit: `PASS`（最终封包文件只读核验零泄漏，此后零改动）
- final_deliverable_sha256: `<08_first_draft.<ext> 的 SHA-256>`
- bound_ledger_sha256: `<06_claim_evidence_ledger.md 的 SHA-256>`
```

---

## 延伸回环：投稿后期刊返修（Revision Loop · `rebuttal/`）

保留原投稿及绑定的账本，按 [自动化协议](automation-protocols.md) §3.1–3.4 逐件匹配投稿基线。返修另建版本，记录审稿要求、逐条改动和局部复核依据，交付前对实际返修稿重走适用检查与 Stage 8。

初稿投稿后收到审稿人或编辑意见时，严禁跳过前置基线核验或下游审计门禁：

### 1. 前置双哈希与绑定核验
严格按 [`automation-protocols.md`](automation-protocols.md) 第三节 §3.1 判定：
- **已核验本流水线返修件（`verified_native_revision`）**：同时逐件核对实际投稿文件 SHA-256、当前 `06_claim_evidence_ledger.md` 冻结哈希及 `PIPELINE_STATE.md` 中 `submission_binding` 三项 100% 匹配 → 直接进入下方步骤 2；
- **外部冷启动返修件或任一哈希/绑定不匹配（`path2_external_revision`）**：先按路径 2 完成缺失文献基线补齐、防泄漏审计、对应范式 Stage 5 独立复核、Stage 6 基线账本重建与 Stage 7 原投稿数字/引文双审计基线后，再进入下方步骤 2。

### 2. 逐条审稿意见账本与残酷诚实核查（`rebuttal/reviewer_comment_ledger.md`）

```markdown
# reviewer_comment_ledger

| Comment ID | Reviewer | 类别 (`Compliance/Leakage` / `Extra Exp or Proof` / `Figure/Readability` / `Claim/Limitation`) | 残酷诚实核查结论 | 确定性路由 (`2→3→4→5→6→7→8` / `3→(4)→5→6→7→8` / `5→6→7→8` / `6→7→8` / `7→8`) | 对应修改位置与状态 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `R1-C1` | `Reviewer 1` | `<category>` | `<实事求是评估，绝不粉饰无法改变的设计局限>` | `<route>` | `<稿件节/表/图 + DONE>` |
```

- **补实验 / 补证明 / 重跑验证路由**：变更核心假设必走 **`Stage 2 → 3 → 4 → 5`**；不动假设但变更协议或由审稿/既有结果驱动新增亚组/终点先过 **`Stage 3`**（登记 `Protocol Amendment Log`，遵守已检视数据后的 `Exploratory` / 独立新数据分界规则；触及划分/样本口径/核心方法/Stage 4 标准须重过 **`Stage 4`**），再过 **`Stage 5`** 独立复核；不改假设与协议的纯补充核验走 **`Stage 5`**；方法调整适用 Stage 8 步骤 3 同等增益覆盖/回滚判据与缺陷修复硬豁免，任何新增评估数据接触须按 `automation-protocols.md` §3.1/§3.2 追加快照；
- **无法事后改变的设计局限**：绝不粉饰或事后编造合理化解释，直接转为诚实披露与合规措辞降调。

### 3. 下游分流、回复信双审计与终版二审封包
- **按改动影响分流**：凡涉及补实验/补证明、主张范围或局限降调、性质标签或符号变动 → 必先经 **Stage 6**（更新 `06_claim_evidence_ledger.md`、性质标签与符号表）再入 **Stage 7**；纯文字表述、图表版式或引文修正（不改变主张与证据口径）→ 直接从 **Stage 7** 推进；
- **Stage 7 同步审计**：更新受影响图表、修订稿正文与回复信 `rebuttal/response_to_reviewers.{md,pdf,docx}`（按目标出口要求载体），重跑 `07_claim_citation_audit.md`（**同步核验修订稿与回复信中出现的全部数字、统计量、引文及方法/代码表述与冻结执行产物 100% 一致且零造假**）；
- **Stage 8 模拟二审全票关闭与零改动封包**：统一经 Stage 8 步骤 1–2（确认修订稿与回复信基线编译/渲染正常并保真去 AI 腔）→ 步骤 3（新建 3–128 席跨厂商独立盲审模拟二审，至少 3 席、最多 128 席自主判断，逐席记录复审裁决，沿用 Stage 8 同等根因整改路由与上限 2 轮闭环规则，**仅当全体席位全票复核确认全部 Fatal/Major 关闭后方可放行**）→ 步骤 4（按目标出口匿名模式与声明终检修订）→ 步骤 5（最终修订稿与回复信完整重编译/重渲染目视、篇幅与零改动只读元数据终检）；全部零硬伤且不再修改交付文件后，保留旧版投稿哈希历史并在 `PIPELINE_STATE.md` 更新新版 `submission_binding`（绑定修订稿与新版冻结账本 SHA-256），交付用户人工终审（**绝不擅自对外提交**）。
