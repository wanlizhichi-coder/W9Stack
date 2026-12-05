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
- **弹性并发全量生产**：按互不重叠的实验组、消融切片、定理/引理模块、文献筛选与编码切片或统计模型任务，联动 [`../../../w9-swarm/SKILL.md`](../../../w9-swarm/SKILL.md) 派发不限个数合规子代理（严格写隔离；模型红线与容错授权遵循 [`../model-routing.md`](../model-routing.md) 与 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1；异质长耗时切片须登记独立停滞预算，禁套 180 秒短波次公式）。

### 2. 分范式对称独立 `verify` 与等价 `clean-replay` 清单

| 范式 / 子类型 | 独立 `verify` 与等价 `clean-replay` 执行要求 | 必存复核产物 |
| :--- | :--- | :--- |
| **范式 A · 实证实验** | 编写独立 `scripts/verify.*` 从原始运行产物独立重算全部主/次指标、消融对比与统计显著性检验；在干净空输出目录跑通 `clean-replay`（大算力训练至少对聚合、评测与统计校验阶段完整重放）；校验无折内/跨时间泄漏 | `experiments/full/`、`scripts/verify.*`、全产物 SHA-256 清单 |
| **范式 B · 纯理论证明（`Deductive`）** | 派发独立只读复核子代理（或形式化 `proof-checker` / Lean / 独立 SymPy 符号计算脚本），**从公理与全部引理到完整主定理逐行独立重证、确认零跳步与零隐含未证假设**；对全部数值/符号边界特例在干净环境重跑确认一致 | `proofs/full/`、独立逐行证明核验记录、边界特例重跑日志与 SHA-256 清单 |
| **范式 C1 · 系统综述 / Meta** | 在干净环境独立重跑完整数据库检索式、PRISMA 纳排计数与双代理抽取抽检；**若含 Meta 分析，还须编写独立 `scripts/verify.*` 从逐研究原始提取值独立重算全部合并效应量、置信区间与异质性统计量（$I^2$/$\tau^2$/$Q$）并跑通 `clean-replay`**。无论是否含 Meta 分析，存在协议冻结前/试筛期暴露或 `UNKNOWN` 研究时，均严格依据 `PIPELINE_STATE.md` §3.2 表 B 逐研究最新快照分流：① 预注册有效且剩余 `Confirmatory Eligible == true` 的未暴露研究足以独立验证/合并 → 分开产出并报告“仅未暴露研究支持的 `Confirmatory` 综合/合并结果”与“含暴露/`UNKNOWN` 条目的全量/敏感性 `Exploratory` 结果”；② 无有效预注册、全部研究均已暴露/`UNKNOWN`，或剩余未暴露研究不足以独立验证/合并 → 显式记录“无合格未暴露验证集合 / 无法估计”并仅报告 `Exploratory` 结果 | `synthesis/full/`、PRISMA 与抽取复核日志、Meta `scripts/verify.*`（如有）与 SHA-256 清单 |
| **范式 C2 · 固定队列推断** | 在干净环境独立重跑完整数据清洗、主统计模型、稳健性检验、异质性检验与缺失值敏感性分析脚本；核验主分析对象、协变量与 `03_method_and_protocol.md` 100% 一致且无隐藏事后删样 | `synthesis/full/`、`scripts/verify.*`、主/稳健性复核输出与 SHA-256 清单 |
| **范式 C3 · 质性研究（`Interpretive`）** | 独立复核全量双审编码一致率（$\kappa$）、分歧仲裁记录、编码本迭代轨迹与**原始证据来源三角映射账本**（每条核心主题可回溯至具体原始访谈/文献/观察编号及反例核查记录） | `synthesis/full/`、全量编码一致率与三角互证审计日志、SHA-256 清单 |

### 3. `05_raw_evidence_bundle.md` 标准化模板与三路门禁分流

```markdown
# 05_raw_evidence_bundle

## 1. 证据绑定上下文
- charter_version: `vJ`
- protocol_version: `vK`
- active_protocol_track: Confirmatory | Exploratory | Deductive | Interpretive   # 与 PIPELINE_STATE.md 枚举一致；C1 混合集合的分层性质在下方逐条证据表与第 3 节体现
- verification_command_or_method: `<scripts/verify.* 命令 或 独立证明/编码复核方式>`
- clean_replay_status: `PASS` | `FAIL`

## 2. 正式证据与 SHA-256 校验清单（仅收录正式隔离目录，不含 pilot）
| Evidence ID | Category (`measured` / `baseline_repro` / `external_published` / `simulation_calibration` / `proof` / `synthesis`) | Artifact Path | SHA-256 | Verify Check ID | Nature Eligibility (`Confirmatory` / `Exploratory` / `Deductive / Verified` / `Interpretive`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `E-01` | `<category>` | `<path>` | `<sha256>` | `CHK-01` | `<nature>` |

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
1. **第一优先级 · 硬缺陷与复核未过禁行分支（`BLOCKED_HARD_DEFECT` / `PAUSED_UNFIXABLE_SOURCE_DEFECT`）**：先核查是否存在数据泄漏、证明致命漏洞、数值违背数学不等式，**或任一证据未通过对应范式独立 `verify` / 等价 `clean-replay` / Stage 3 冻结核验标准（如复核不一致、$\kappa$ 未达阈值、证明存在非致命跳步或隐含未证假设、`clean_replay_status = FAIL`）** → 任一触发即**严禁放行进入 Stage 6**；可修复时按 [`automation-protocols.md`](automation-protocols.md) 第三节 §3.2 回退 **Stage 3**（改核心假设先回 **Stage 2** 并必重过 **Stage 4**；不动假设但触及划分/样本口径/核心方法/Stage 4 标准同样须重过 **Stage 4**）再重跑 Stage 5；属不可消除的源数据硬伤时立即记录反证并触发 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.3 #5 熔断上报。
2. **第二优先级 · 未达支持判据分流分支（`NOT_SUPPORTED_OR_INCONCLUSIVE`）**：全部证据均通过对应范式独立复核、等价 `clean-replay` 与 Stage 3 冻结核验标准且零泄漏/零硬缺陷，再对照 `02_hypothesis_charter.md` 核查核心假设——凡**未完全满足支持判据**的全部情形（包括核心假设被真实证伪、仅部分成立，或因检验功效不足/置信区间同时跨越支持与证伪阈值而呈**证据不足 / `Inconclusive`**），**严禁跳过投票直接放行**，必须按 [`automation-protocols.md`](automation-protocols.md) 第四节发起 **3–5 席跨厂商投票** 择一（单条回环边上限 2 次）：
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
```

- **定标校验规则**：
  - `Partially Supported` 必须先收窄适用范围或降调为探索性，**直至降调后的精确表述被绑定证据 100% `Supported`** 方可保留；
  - `Unsupported` 一律剔除出核心贡献，必要时如实转入 Limitations / 阴性结果讨论；
  - 四类性质标签严格按范式承接 Stage 3/5 资格锁（A/C1/C2 仅允许 `Confirmatory` 或 `Exploratory`；B 标注 `Deductive / Verified`；C3 标注 `Interpretive`）。

### 2. `06_paper_blueprint.md` 标准化模板（多 Skill 协同叙事定案 + 大纲 + 图表蓝图 + 全局符号/术语表）

- **目标期刊叙事 Skill 自动搜索与 `/w9-swarm` 多 Skill 协同定案流程**：
  1. 依据 `00_intake_spec.md` 锁定的 `target_venue`、学科领域与范式，**自动扫描本机已安装的 skills 目录**（如 `~/.agents/skills/*/SKILL.md` 的 `name`/`description`），筛选所有相关的目标期刊/领域叙事与学术写作 skill；
  2. 联动 [`../../../w9-swarm/SKILL.md`](../../../w9-swarm/SKILL.md) 并行派发多个合规只读子代理（容错授权遵循 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1），**每个子代理各自读入并应用不同的匹配 skill**，严格在 `06_claim_evidence_ledger.md` 约束内独立给出目标期刊叙事主轴、章节节奏、摘要/引言策略与图表编排提案；
  3. 主线程汇总各 skill 视角提案的共识并融合定案；若存在互斥叙事主轴或重大结构分歧，按 [`automation-protocols.md`](automation-protocols.md) 第四节发起 3–5 席跨厂商投票拍板；
  4. 若本机零匹配到相关叙事/写作 skill，自动降级为抽样该目标期刊近 1–2 年 3–5 篇已发表范文提炼叙事惯例并入账；**所有叙事定案均严禁突破证据账本与性质标签边界**。

```markdown
# 06_paper_blueprint

## 0. 目标期刊叙事 Skill 自动检索与 `/w9-swarm` 多 Skill 协同定案
- target_venue: `<来自 00_intake_spec.md>`
- discovered_installed_skills: `[<自动扫描命中的已安装 skill 列表，零命中则填 [] 并走近期范文降级>]`
- swarm_skill_proposals:
  - `<子代理 1 / skill-A>`: `<该 skill 视角下的叙事骨架、引言节奏与图表编排提案摘要>`
  - `<子代理 2 / skill-B>`: `<该 skill 视角下的叙事骨架、引言节奏与图表编排提案摘要>`
- synthesized_narrative_decision: `<主线程融合共识（或投票 V-ID 裁决）后的最终期刊叙事方案，及 Stage 7 沿用的写作 skill 清单>`

## 1. 证据驱动论文结构大纲（受 00_intake_spec.md 篇幅硬上限约束）
| 章节 | 服务的 Claim ID | 核心逻辑递进（每段目标） | 目标篇幅占比 / 字数 | 主文 / 附录分流 |
| :--- | :--- | :--- | :--- | :--- |
| `1. Introduction` | `C-01, C-02` | `<痛点 → Gap → 方法直觉 → 严格闭环的贡献列表>` | `<如 1.2 页>` | 主文 |
| `...` | `...` | `...` | `...` | `...` |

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
  - 叙事主轴或主次图表取舍存在分歧 → 按 [`automation-protocols.md`](automation-protocols.md) 第四节发起 3–5 席跨厂商投票；
  - 审计后**发现关键证据缺口**，或剔除/降调后剩余核心贡献不足以成文 → 经 3–5 席跨厂商投票选择回流 **Stage 5** 补跑缺失验证（变更核心假设必走 `Stage 2→3→4→5`；新增/修订协议或亚组/终点先过 `Stage 3` 登记 `Protocol Amendment` 并按需重过 `Stage 4`），或回退 `Stage 2→3→4` 调整课题与方法；单条回环边耗尽上限（2 次）仍不足支撑则按 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.3 #5 熔断上报。

### 3. Stage 6 出口门禁核验
- [ ] 保留的每条核心贡献 100% 对应已复核且经合规定调的 `Supported` 证据条目，并显式标明四类性质标签之一；
- [ ] 已完成本机已安装目标期刊/领域相关叙事与写作 skill 自动检索，并通过 `/w9-swarm` 派发不同 skill 视角子代理共同确定最终叙事方案（零匹配时已走目标期刊近期范文降级，且未突破证据账本）；
- [ ] `06_paper_blueprint.md` 的章节大纲、图表蓝图与全局符号/术语表全部冻结，且符合 `00_intake_spec.md` 篇幅硬上限规划。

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

> **多子代理并发起草写隔离规则**：按复杂度联动 [`../../../w9-swarm/SKILL.md`](../../../w9-swarm/SKILL.md) 派发不限个数合规写入子代理时，所有子代理共享只读冻结上下文（`06_claim_evidence_ledger.md`、`06_paper_blueprint.md` 含 Stage 6 共同确定的期刊叙事方案与配套写作 skill 规范、`refs.bib` 与已验图表清单），并强制绑定**互不重叠的章节源文件白名单**（如 `sec_results.*`、`sec_method.*`、`sec_related.*`）；严禁因迎合期刊叙事风格而突破证据账本或性质标签；模型红线与容错授权遵循 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1；全部章节落盘后由**主线程亲自统稿**，消除术语漂移、统一文风与交叉引用编号（默认输出规范语义样式的 Word `.docx`，含原生 OMML 公式、学术三线表与 Zotero 引文域）。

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
| `Intro L18` | `@key2025` | `PASS (DOI 核实)` | `PASS` | `VERIFIED` |

## C. 双审计汇总结论
- numeric_and_label_deviation_count: `0`
- unverified_or_misattributed_citation_count: `0`
- all_figures_visually_inspected: `true`
```

### 4. Stage 7 出口门禁核验
- [ ] 全部章节完整，全局符号与术语与 `06_paper_blueprint.md` 100% 统一；
- [ ] `07_claim_citation_audit.md` 确认数字与性质标签回溯偏差为 `0`、全部引文 100% 真实准确、所有图表已目视过关。

---

## Stage 8：实渲染验收、对抗审稿与初稿封包（`08_mock_review_and_qa.md` & `08_first_draft.*`）

严格按以下 **5 步不可颠倒顺序** 执行，确保最终交付文件在全部修订完成后通过终版重渲染与零改动只读终检：

### 步骤 1：初次编译 / 渲染基线检查（默认 Word DOCX + Microsoft Word 软件，兼顾其他载体）
- **Word DOCX（默认载体）**：默认调用本机 **Microsoft Word 软件** 核查语义样式层级、原生 OMML 公式、三线表排版、刷新 Zotero 引文域并导出渲染检查（不默认使用 LibreOffice 等替代品近似渲染）；
- **LaTeX**：跑通完整编译链（含参考文献编译），确认零编译报错、零 `??` 未解析交叉引用/引文；
- **Markdown**：执行实际渲染预览，核查数学公式语法、表格对齐、图片嵌入与全部相对链接零断链。

### 步骤 2：四维许愿体检与保真去 AI 腔
- 按 [`../../../w9-better-100x/references/wishful-lenses.md`](../../../w9-better-100x/references/wishful-lenses.md) 与 [`../../principles/wishful-leverage-lenses.md`](../../principles/wishful-leverage-lenses.md) 执行精修：删减冗余铺垫与重复图表（L2）、将历史踩坑与审稿硬伤固化为自动化一致性/防泄漏校验（L3）、抽检并证明或证伪关键隐式不变量与假设边界（L4）；
- 清除机械过渡词与 AI 套话，**严禁篡改原始事实、更改统计结论，或将 `Exploratory` / `Interpretive` 拔高为 `Confirmatory`**。

### 步骤 3：3–5 席跨厂商对抗性模拟审稿与整改闭环
- **盲审席位角色分工**（联动 [`../../../w9-multi-agent-review/SKILL.md`](../../../w9-multi-agent-review/SKILL.md)，选派 3–5 个跨提供方 GPT / Gemini / Claude 独立只读合规子代理；模型红线与容错授权遵循 [`../model-routing.md`](../model-routing.md) 与 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1）：
  - **席位 1（严苛 Reviewer #2）**：专攻新颖性、核心贡献强度、基线公平性、叙事漏洞与拒稿致命点；
  - **席位 2（方法学 / 防泄漏 / 证明 / 暴露审计员）**：按所属范式（A/B/C1/C2/C3）深挖数据泄漏、暴露资格、证明跳步、统计假设违背或编码一致率缺陷；
  - **席位 3（数字 / 引文 / 图表 / 性质标签一致性审计员）**：对照 `06_claim_evidence_ledger.md` 与 `07_claim_citation_audit.md` 核查摘要/正文/图表零偏差与性质标签合规；
  - **席位 4–5（高风险稿件可选增补）**：领域细分化专家与可读性/版式审校员。
- **问题分级与确定性根因路由**（全部 `Fatal` 与 `Major` 必须整改闭环；整改后须**新建同等规模 3–5 席独立盲审子代理逐席复审，仅当全体席位全票复核确认 Fatal/Major 均已关闭且返回 `PASS` 方可通过**；整改闭环上限 **2 轮**，超限仍有未清零 Fatal/Major 则标为阻塞上报，绝不强行封包）：
  - 需补实验或补证明：变更核心假设走 **`Stage 2 → 3 → 4 → 5 → 6 → 7 → 8`**；不动假设但改协议/新增亚组或终点走 **`Stage 3`（登记 `Protocol Amendment`、遵循探索性/独立新数据分界并按需重过 `Stage 4`）`→ 5 → 6 → 7 → 8`**；不动假设与协议仅补跑验证走 **`Stage 5 → 6 → 7 → 8`**；
  - 需主张收窄、局限降调、性质标签或符号变动：走 **`Stage 6 → 7 → 8`**（同步更新账本、正文/摘要/局限与双审计）；
  - 纯文本、图表版式、数字或引文笔误修正：走 **`Stage 7 → 8`**；
  - 存在重大路径分歧时按 [`automation-protocols.md`](automation-protocols.md) 第四节投票定案。

### 步骤 4：按目标出口匿名模式与合规声明终检修订（置于终版渲染之前）
- 严格依据 `00_intake_spec.md` 凭官方规范查证的 `anonymity_mode` 执行：
  - `double_blind`：彻底脱敏正文、图表、脚注与补充材料中的作者、单位、基金号、致谢、本地路径与非匿名仓库链接；
  - `single_blind` / `open_review` / `thesis_named`：核验真实署名、单位、基金资助编号与致谢完整无误；
- 核查并补齐伦理批件/豁免声明、利益冲突声明、Data & Code Availability 与复现包清单；
- **步骤 4 改动路由门禁**：若本步增删触及正文结论、主张范围或证据口径 → 必须按步骤 3 路由回流 **`Stage 6 → 7 → 8`**（先更新账本、重跑双审计，再重过盲审）；若触及数字或引文笔误 → 回流 **`Stage 7 → 8`**；若仅为不涉及主张/数字/引文的纯合规声明与匿名化文本补齐 → 直接进入步骤 5。

### 步骤 5：最终交付版完整重编译 / 重渲染、目视与零改动只读终检
1. **完整重编译 / 重渲染**：步骤 1–4 全部定稿冻结后，对实际拟交付的 `08_first_draft.{pdf,docx,md}` 重新执行完整编译/渲染；
2. **全载体目视与篇幅上限验收**：实际查看最终交付版本渲染图——PDF/DOCX 逐页目视零溢出、零裁切、零断页异常与零 `??`；Markdown 渲染预览通篇核验公式、图表、表格与相对链接零断链；三类载体一律核验严格满足 `00_intake_spec.md` 锁定的 `page_word_limit`；
3. **最终封包文件零改动只读终检**：对刚生成的最终交付文件执行**只读元数据/匿名检查**——双盲出口核验最终 PDF 元数据（Author/Creator/Producer/文件路径）、DOCX 核心属性/批注/修订记录，或 Markdown 头部元数据/注释/本地路径，确认零身份泄漏；
4. **终检异常回流规则**：若发现任何排版、篇幅或元数据问题，清理修正后按变动影响重新走完对应门禁（波及结论/证据口径回 `6→7→8`；波及正文内容/数字/引文回 `7→8`；纯元数据清理或零内容变动版式微调则**完整重跑本步骤 5 全套重编译、目视、篇幅与只读终检**）；
5. **零改动冻结与交接**：确认全部零硬伤且**不再对交付文件做任何修改**后，计算最终交付文件 SHA-256，在 `PIPELINE_STATE.md` 的 §2（格式见 [`automation-protocols.md`](automation-protocols.md) 第二节 Schema）冻结 `submission_binding`（同时绑定最终交付文件 SHA-256 与冻结 `06_claim_evidence_ledger.md` SHA-256），更新状态为 `FIRST_DRAFT_READY` 并交付初稿包（**严禁擅自对外提交投稿**）。

### `08_mock_review_and_qa.md` 标准化模板

```markdown
# 08_mock_review_and_qa

## 1. 初次编译/渲染与四维体检摘要
- initial_build_and_render: `PASS`
- wishful_lenses_polish_summary: `<L2 删减项 / L3 自动化防线核查 / L4 隐式假设证明或反例；确认事实与性质标签零篡改>`

## 2. 3–5 席模拟审稿与整改闭环记录（上限 2 轮；须全票复核关闭全部 Fatal/Major）
| Cycle | Reviewers (Models & Roles) | Per-Seat Verdicts (`PASS`/`FAIL`) | Fatal Count | Major Count | Remediation Route (`2/3/5/6/7→8`) | Unanimous Fatal/Major Closure (`true`/`false`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Cycle 1` | `<Seat 1..N>` | `<S1:PASS/FAIL, ...>` | `<n>` | `<m>` | `<routes>` | `false` |
| `Cycle 2` | `<Fresh Seat 1..N>` | `<S1:PASS, ..., SN:PASS>` | `0` | `0` | `-` | `true`（全票关闭方可进入步骤 4–5 封包） |

## 3. 匿名模式、合规声明与终版只读封包终检
- anonymity_mode_verified: `double_blind | single_blind | open_review | thesis_named`
- declarations_checked: `Ethics / COI / Data & Code Availability`
- final_rerender_visual_qa: `PASS`（全页/全篇目视零硬伤）
- page_word_limit_check: `<实测页数或字数> <= <00_intake_spec.md 硬上限>` (`PASS`)
- readonly_metadata_audit: `PASS`（最终封包文件只读核验零泄漏，此后零改动）
- final_deliverable_sha256: `<08_first_draft.<ext> 的 SHA-256>`
- bound_ledger_sha256: `<06_claim_evidence_ledger.md 的 SHA-256>`
```

---

## 延伸回环：投稿后期刊返修（Revision Loop · `rebuttal/`）

初稿投稿后收到审稿人或编辑意见时，严禁跳过前置基线核验或下游审计门禁：

### 1. 前置双哈希与绑定核验
严格按 [`automation-protocols.md`](automation-protocols.md) 第三节 §3.1 判定：
- **已核验本流水线返修件（`verified_native_revision`）**：同时确认实际投稿文件 SHA-256、当前 `06_claim_evidence_ledger.md` 冻结哈希及 `PIPELINE_STATE.md` 中 `submission_binding` 三项 100% 匹配 → 直接进入下方步骤 2；
- **外部冷启动返修件或任一哈希/绑定不匹配（`path2_external_revision`）**：先按路径 2 完成缺失文献基线补齐、防泄漏审计、对应范式 Stage 5 独立复核、Stage 6 基线账本重建与 Stage 7 原投稿数字/引文双审计基线后，再进入下方步骤 2。

### 2. 逐条审稿意见账本与残酷诚实核查（`rebuttal/reviewer_comment_ledger.md`）

```markdown
# reviewer_comment_ledger

| Comment ID | Reviewer | 类别 (`Compliance/Leakage` / `Extra Exp or Proof` / `Figure/Readability` / `Claim/Limitation`) | 残酷诚实核查结论 | 确定性路由 (`2→3→4→5→6→7→8` / `3→(4)→5→6→7→8` / `5→6→7→8` / `6→7→8` / `7→8`) | 对应修改位置与状态 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `R1-C1` | `Reviewer 1` | `<category>` | `<实事求是评估，绝不粉饰无法改变的设计局限>` | `<route>` | `<稿件节/表/图 + DONE>` |
```

- **补实验 / 补证明 / 重跑验证路由**：变更核心假设必走 **`Stage 2 → 3 → 4 → 5`**；不动假设但变更协议或由审稿/既有结果驱动新增亚组/终点先过 **`Stage 3`**（登记 `Protocol Amendment Log`，遵守已检视数据后的 `Exploratory` / 独立新数据分界规则；触及划分/样本口径/核心方法/Stage 4 标准须重过 **`Stage 4`**），再过 **`Stage 5`** 独立复核；不改假设与协议的纯补充核验走 **`Stage 5`**；
- **无法事后改变的设计局限**：绝不粉饰或事后编造合理化解释，直接转为诚实披露与合规措辞降调。

### 3. 下游分流、回复信双审计与终版二审封包
- **按改动影响分流**：凡涉及补实验/补证明、主张范围或局限降调、性质标签或符号变动 → 必先经 **Stage 6**（更新 `06_claim_evidence_ledger.md`、性质标签与符号表）再入 **Stage 7**；纯文字表述、图表版式或引文修正（不改变主张与证据口径）→ 直接从 **Stage 7** 推进；
- **Stage 7 同步双审计**：更新受影响图表、修订稿正文与回复信 `rebuttal/response_to_reviewers.{md,pdf,docx}`（按目标出口要求载体），重跑 `07_claim_citation_audit.md`（**同步核验修订稿与回复信中出现的全部数字、统计量与引文 100% 一致且零造假**）；
- **Stage 8 模拟二审全票关闭与零改动封包**：统一经 Stage 8 步骤 1–2（确认修订稿与回复信基线编译/渲染正常并保真去 AI 腔）→ 步骤 3（新建 3–5 席跨厂商独立盲审模拟二审，逐席记录复审裁决，沿用 Stage 8 同等根因整改路由与上限 2 轮闭环规则，**仅当全体席位全票复核确认全部 Fatal/Major 关闭后方可放行**）→ 步骤 4（按目标出口匿名模式与声明终检修订）→ 步骤 5（最终修订稿与回复信完整重编译/重渲染目视、篇幅与零改动只读元数据终检）；全部零硬伤且不再修改交付文件后，保留旧版投稿哈希历史并在 `PIPELINE_STATE.md` 更新新版 `submission_binding`（绑定修订稿与新版冻结账本 SHA-256），交付用户人工终审（**绝不擅自对外提交**）。
