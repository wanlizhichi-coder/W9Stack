# 科研流水线全自动协议、状态机与投票规范（Automation Protocols）

- **单一真源（SSOT）声明**：本手册隶属于 [`../../playbooks/paper-pipeline.md`](../../playbooks/paper-pipeline.md)，为其提供可执行的状态文件 Schema、目录布局、双轨切入与级联失效算法、跨厂商多子代理投票细则及容错/熔断操作契约；任何口径冲突一律以主干 Playbook 为准。
- **关联规范**：
  - 多模型路由与禁 `fable 5.2` 红线：[`../model-routing.md`](../model-routing.md)
  - 弹性多子代理编排：[`../../../w9-swarm/SKILL.md`](../../../w9-swarm/SKILL.md)
  - 跨厂商盲审门禁：[`../../../w9-multi-agent-review/SKILL.md`](../../../w9-multi-agent-review/SKILL.md)
  - 证据边界与干净重放原则：[`../../principles/evidence-boundary.md`](../../principles/evidence-boundary.md)、[`../../principles/clean-replay-reproducibility.md`](../../principles/clean-replay-reproducibility.md)、[`../../principles/cross-provider-blind-review.md`](../../principles/cross-provider-blind-review.md)

---

## 一、目标科研项目标准目录与产物映射

在目标科研项目根目录（`<PROJECT_ROOT>`）统一采用以下结构，确保任意阶段可断点续跑、独立重放且四类证据物理隔离：

```text
<PROJECT_ROOT>/
├── PIPELINE_STATE.md                  # 全局状态机、哈希登记、暴露锁、投票与回环计数
├── 00_intake_spec.md                  # Stage 0：环境盘点、研究定位与凭文件核验的合规硬约束
├── requirements/                      # S1 需求版本与变更来源，按 v1.json、v2.json… 追加
├── audit/                             # 各版检查报告、复核证据与交付清单，置于受检文件之外
├── 01_landscape_matrix.md             # Stage 1：前沿格局、SOTA 失效边界与结构性 Gap
├── refs.bib                           # Stage 1 生成并在 Stage 7 双审计锁定的真实文献库
├── 02_hypothesis_charter.md           # Stage 2：版本化选题立项书（主/备选假设与证伪记录）
├── 03_method_and_protocol.md          # Stage 3：方法设计与冻结协议（含 Protocol Amendment Log 与模块取舍/回滚记录）
├── 04_pilot_killtest_report.md        # Stage 4：最小探针与 Kill-Test 裁决报告（含 Engineer 留痕）
├── 05_raw_evidence_bundle.md          # Stage 5：全量证据索引、独立复核结果、负向消融与 SHA-256 清单
├── 06_claim_evidence_ledger.md        # Stage 6：主张 ↔ 证据账本（支撑态 + 四类性质标签）
├── 06_paper_blueprint.md              # Stage 6：先证据后大纲、图表蓝图与全局符号/术语表
├── 07_claim_citation_audit.md         # Stage 7：数字、引文与方法执行一致性审计报告
├── 08_mock_review_and_qa.md           # Stage 8：四维体检、3–128 席模拟审稿与终版只读终检记录
├── 08_first_draft.{pdf,docx,md}       # Stage 8：最终交付初稿（按目标载体生成，终检后零改动）
├── experiments/
│   ├── pilot/                         # Stage 4 范式 A 探针/开发折产物（按 v<K>_r0/r1/r2 只追加，严禁覆写前轮或混入主证据）
│   └── full/                          # Stage 5 范式 A 全量证据（四类物理隔离）
│       ├── measured/                  # 真实实测主产物
│       ├── baseline_repro/            # 原始基线复现产物
│       ├── external_published/        # 外部公开对照数值档案（附出处）
│       └── simulation_calibration/    # 模拟校准/合成对照产物
├── proofs/                            # 范式 B：pilot 校验、完整证明链与形式化/符号校验脚本
├── synthesis/                         # 范式 C：C1 PRISMA/Meta 提取与双审日志；C2 队列脚本；C3 编码本与三角互证
├── scripts/                           # 独立 verify.*、clean-replay 脚本、图表脚本及按需生成的 S1–S5 检查
├── figures/                           # Stage 7 出版级矢量/高清图表（附源码与目视核验记录）
├── manuscript/                        # LaTeX / DOCX / Markdown 源文件与编译中间目录
└── rebuttal/                          # Revision Loop：逐条审稿意见账本与 Response to Reviewers
```

> **物理隔离铁律**：`experiments/pilot/`、`simulation_calibration/`、`external_published/` 与 `measured/` 必须保持目录与文件名分离；图表与正文引用的正式主结论只能索引经 Stage 5 独立 `verify` 与等价 `clean-replay` 通过的正式产物。

---

## 二、`PIPELINE_STATE.md` 标准化 Schema

每次阶段切换、需求变更、受审版本变更、协议修订、投票落锤、自愈/回环计数变更或暂停熔断时，必须同步落盘更新 `<PROJECT_ROOT>/PIPELINE_STATE.md`：

```markdown
# PIPELINE_STATE

## 1. Run Metadata & Intake Lock
- project_id: <kebab-case-id>
- current_stage: Stage 0 | Stage 1 | ... | Stage 8 | Revision Loop
- status: IN_PROGRESS | PAUSED_BLOCKED | FIRST_DRAFT_READY | IN_REVISION
- entry_mode: path1_fresh_or_resume | path2_external_results | path2_external_draft | path2_external_revision | verified_native_revision
- research_topic: <用户给定的研究题目或主题>                                  # 必须由用户指定
- target_venue: <期刊/顶会/学位/综述出口>                                      # 必须由用户指定，严禁投票
- paradigm: A | B | C1 | C2 | C3  # 用户指定的主范式，附加核验见 Stage 3 逐主张计划
- requirements_version: <当前生效版本、相对路径、SHA-256、前版摘要与变更依据索引>
- output_baseline: <主源相对路径与版本，含主文、补充材料及适用模板>
- deliverables: [<目标文件、格式、对象类型、编辑器、允许差异及适用需求 ID>]
- output_format: docx | latex | markdown                                     # 主载体，默认 docx（且默认使用 Microsoft Word 软件）
- docx_app: microsoft_word                                                   # Word 载体默认使用本机 Microsoft Word 软件
- language: zh | en
- anonymity_mode: double_blind | single_blind | open_review | thesis_named   # 凭出口官方规范查证，严禁投票
- page_word_limit: <引用当前有效的篇幅要求 ID、范围与计数口径>
- ethics_and_data_clearance: <VERIFIED(<批件/授权文件路径>) | NOT_APPLICABLE | MISSING_BLOCKED>
- fault_tolerance_authorized: false                                          # 默认 false；仅用户显式授权容错时置 true
- last_updated_utc: <YYYY-MM-DDTHH:MM:SSZ>

## 2. Stage Artifact Registry & Version Hashes（每文件独立一行精确记录 SHA-256）
| Stage | Artifact Path | Version | SHA-256 | Gate Status | Invalidated By |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Stage 0 | `00_intake_spec.md` | v1 | `<sha256>` | PASS | - |
| Stage 1 | `01_landscape_matrix.md` | v1 | `<sha256>` | PENDING | - |
| Stage 1 | `refs.bib` | v1 | `<sha256>` | PENDING | - |
| ... | ... | ... | ... | ... | ... |
| Stage 6 | `06_claim_evidence_ledger.md` | v1 | `<ledger_sha256>` | PENDING | - |
| Stage 8 | `08_first_draft.<ext>` | v1 | `<draft_sha256>` | PENDING | - |

- submission_binding: `{ submitted_artifact: "08_first_draft.<ext>", submitted_sha256: "<draft_sha256>", bound_ledger_version: "v1", bound_ledger_sha256: "<ledger_sha256>" }`  # Stage 8 封包投稿时冻结；返修进入 `verified_native_revision` 须三项（投稿文件哈希、账本哈希、绑定关系）全部 100% 匹配
- release_manifest: <本版交付清单相对路径及 SHA-256，列出所有交付文件与各自的源版本、SHA-256、审查记录。交付包另记包摘要>
- audit_results: [<检查编号、输入版本、运行命令、报告路径、人工复核位置、状态及影响范围>]

## 3. Protocol Track, Sample Access & Exposure Lock
- active_protocol_track: Confirmatory | Exploratory | Deductive | Interpretive  # 主轨，混合论文另按主张记录资格与协议版本
- protocol_version: v1
- protocol_freeze_timestamp_utc: <YYYY-MM-DDTHH:MM:SSZ | UNVERIFIED>

### 3.1 Paradigm A / C2 Assessment Data First-Access Lock（不可变事件 + 分时点资格快照）

#### A. 资源首次访问事件表（仅在真实首次访问时追加 1 行，纯不可变；未访问资源不建行）
| Resource ID | Role (`final_test_set` / `real_cohort_outcomes`) | First Access UTC (append-only) | Access Phase (`pre_freeze` / `pilot(vK)` / `formal_eval(vK)`) |
| :--- | :--- | :--- | :--- |
| `<dataset_or_cohort>` | `final_test_set` | `<T_eval_v1>` | `formal_eval(v1)` |

#### B. 按协议版本与判定时点追加的验证性资格快照（同版本关键节点与升版时均追加新行，取同版本最新时点为准）
| Protocol Version | Snapshot UTC | Protocol Freeze UTC | Resource ID | Access Status (`UNACCESSED` / `ACCESSED` / `UNKNOWN`) | Confirmatory Eligible | Basis |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `v1` | `<T_v1>` | `<T_v1>` | `<dataset_or_cohort>` | `UNACCESSED`（日志覆盖期可核验且表 A 无记录） | `true` | `v1` 冻结时经可核验日志确认未访问 |
| `v1` | `<T_s5_v1>` | `<T_v1>` | `<dataset_or_cohort>` | `UNACCESSED` at `T_v1`（于 `T_eval_v1 > T_v1` 首次访问） | `true` | `v1` 探针期未访问，正式评测晚于 `T_v1` |
| `v2` | `<T_v2>` | `<T_v2>` | `<dataset_or_cohort>` | `ACCESSED` at `T_eval_v1 < T_v2` | `false` | 已于 `v2` 冻结前在 `v1` 正式评测访问，对 `v2` 失去独立验证资格 |
| `ext` | `<T_intake>` | `<T_ext or UNVERIFIED>` | `<external_dataset>` | `UNKNOWN`（缺少可核验访问日志） | `false` | 路径 2 无法证实访问时序，一律降为 `Exploratory` |

> 注：未曾访问的资源不在表 A 建行（严禁先写 `NEVER` 再覆写）。**仅当对应时间段的访问日志覆盖可核验且表 A 无记录时，状态才认定为 `UNACCESSED`；若外部材料缺少可核验访问日志，一律记为 `UNKNOWN` 且 `Confirmatory Eligible = false`**。同一协议版本在协议冻结、探针结束及 Stage 5 正式取数前均按时点追加快照，**始终以该版本最新 `Snapshot UTC` 行作为当前权威判定**，保留全部历史行。

### 3.2 Paradigm C1 Per-Study Exposure Registry（不可变事件 + 分时点资格快照）

#### A. 逐研究首次访问结局/效应事件表（仅在真实首次查看时追加 1 行，纯不可变；未查看研究不建行）
| Study ID | First Outcome/Effect Access UTC (append-only) | Access Phase (`pre_freeze` / `pilot_screening(vK)` / `formal_extraction(vK)`) |
| :--- | :--- | :--- |
| `<study_id_2>` | `<T_pilot_v1>` | `pilot_screening(v1)` |
| `<study_id_3>` | `<T_ext_v1>` | `formal_extraction(v1)` |

> 注：任何事后纳排标准变更均记录在下方第 4 节 `Protocol Amendment Log`（含关联暴露条目），不回写表 A，保证表 A 100% 纯不可变。

#### B. 按协议版本与判定时点追加的验证性资格快照（协议冻结、试筛结束、Stage 5 取数前及升版时均追加新行，取同版本最新时点为准）
| Protocol Version | Snapshot UTC | Protocol Freeze UTC | Study ID | Access Status (`UNACCESSED` / `ACCESSED` / `UNKNOWN`) | Confirmatory Eligible | Basis |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `v1` | `<T_v1>` | `<T_v1>` | `<study_id_2>` | `UNACCESSED`（日志可核验且表 A 无记录） | `true` | `v1` 冻结时尚未查看结局/效应 |
| `v1` | `<T_s4_end>` | `<T_v1>` | `<study_id_2>` | `ACCESSED` (`pilot_screening(v1)` at `T_pilot_v1`) | `false` | 试筛期已查看结局/效应（无论是否修改纳排标准均排除），覆盖 `v1` 冻结时旧判定成为最新权威结果 |
| `v1` | `<T_s5_v1>` | `<T_v1>` | `<study_id_3>` | `UNACCESSED` at `T_v1`（后于 `T_ext_v1 > T_v1` 正式提取首次查看） | `true` | `v1` 冻结前与试筛期均未查看，正式提取晚于 `T_v1` |
| `v2` | `<T_v2>` | `<T_v2>` | `<study_id_3>` | `ACCESSED` at `T_ext_v1 < T_v2` | `false` | 已于 `T_v2` 冻结前在 `v1` 正式提取查看，对 `v2` 失去独立验证资格 |
| `ext` | `<T_intake>` | `<T_ext>` | `<study_id_4>` | `UNKNOWN`（缺失逐研究访问日志） | `false` | 无法证实未暴露时序，不得计入独立 `Confirmatory` 验证集合 |

> 注：**仅当访问日志覆盖可核验且表 A 无记录时，方可记为 `UNACCESSED`；外部材料缺失可核验访问记录时必须记为 `UNKNOWN` 且 `Confirmatory Eligible = false`**。对任一协议版本 `vK`，须在协议冻结、试筛结束与 Stage 5 正式取数前按时点追加快照，**始终以该研究在 `vK` 下的最新 `Snapshot UTC` 行为当前权威资格**；仅当该研究未在 `vK`（或更早版本）试筛期查看结局/效应、且日志可核验地证实其截至 `vK` 冻结时未查看（或首次查看晚于 `vK` 冻结时间且属正式提取阶段）时（无论修订日志是否修改过纳排标准），`Confirmatory Eligible` 才为 `true`。

### 3.3 Paradigm C3 Qualitative Pilot Exposure Registry
| Sample ID | Exposed in Pilot Coding | Codebook Version | Handling Policy |
| :--- | :--- | :--- | :--- |
| `<sample_id>` | `true / false` | `v1` | `<透明披露/复编口径>` |

### 逐项验证计划（混合型论文）
| Claim ID | 证据类型 | 适用轨与协议版本 | 适用资源及暴露快照 | 核验方法、判据与 CHK ID |
| :--- | :--- | :--- | :--- | :--- |
| <ID> | <证明、算法、算例、实测等> | <轨、版本> | <引用前表或 N/A 与原因> | <独立检查与证据索引> |

## 4. Protocol Amendment Log Summary
| Version | UTC | Trigger Stage | Touches Core Hypothesis | Touches Split/Sample/Method/S4 Criteria | Stage 4 Invalidated | Summary & Diff Pointer |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `v1` | `<UTC>` | `Stage 3` | `false` | `false` | `false` | Initial frozen protocol |

## 5. Multi-Agent Voting Ledger
| Vote ID | Stage | Topic | Frozen Candidates (`A < B < ...`) | Quorum (`N_valid / Providers`) | Round 1 Tally | Runoff Tally | Winner | Replacement Notes | Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `V-01` | `Stage 2` | 主课题择优 | `A: ..., B: ..., C: ...` | `3 / 3` | `A:2, B:1, C:0` | `-` | `A` | `none` | `<≤2句摘要>` |

## 6. Self-Healing, Replacement & Scientific Loop Counters
- engineering_self_healing: `{ "<error_key>": 0 }`           # 单点上限 3（仅限工程/环境/编译报错未产出有效结果前，与 Stage 4 Engineer 互斥）
- stage4_engineer_rounds:
  - current_protocol_vK: 0/2                                 # 同 (charter_version, protocol_version) 上限 2
  - cumulative_charter_vJ: 0/3                               # 同 charter_version 跨 S4->S3->S4 累计上限 3（回环不重置）
  - global_project_total: 0/4                                # 全项目绝对上限 4（回环不重置）
- authorized_slice_replacements: `{ "<slice_id>": 0 }`       # 仅授权容错时启用：执行/评审切片上限 2，投票席位上限 1
- scientific_loop_edges:
  - `S2->S1`: 0/2
  - `S4->S2->S3->S4`: 0/2
  - `S4->S3->S4`: 0/2
  - `S5->S2->S3->S4->S5`: 0/2
  - `S5->S3->S5_or_S4`: 0/2
  - `S6->S5_or_upstream`: 0/2
  - `S8_mock_review_cycles`: 0/2
  - `Revision_loop_cycles`: 0/2

## 7. Residual Risks & Blocking Diagnostics
- active_blockers: `none`
- residual_risks:
  - `<如有需诚实披露的残余局限或风险>`
```

---

## 三、Stage 0 双轨切入与级联失效判定算法

所有任务（包括新建、半程续跑、接手外部材料或投稿返修）均必须先经 **Stage 0** 建立 `00_intake_spec.md` 与 `PIPELINE_STATE.md`，并按以下确定性逻辑路由：

### 3.1 入口路径分流判定

1. **已核验本流水线返修件（`verified_native_revision`）**：
   - 同时满足三项核验方可直入 **Revision Loop**：① 存在本流水线生成的 `PIPELINE_STATE.md` 与 `06_claim_evidence_ledger.md`；② 实际投稿文件的 SHA-256 与 `PIPELINE_STATE.md` 登记的交付版哈希 **100% 一致**（多文件投稿逐件核对 `release_manifest` 所列的投稿文件，缺清单或缺件按不匹配处理）；③ 当前 `06_claim_evidence_ledger.md` 的 SHA-256 与 `PIPELINE_STATE.md` 登记的 Stage 6 冻结账本哈希 **100% 一致**，且账本绑定版本与该投稿版本严格对应。**任一项缺失或哈希不符，一律按下方 `path2_external_revision` 走外部返修基线重建**。
2. **路径 1 · 从零启动 / 本流水线半程续跑（`path1_fresh_or_resume`）**：
   - 严格按 `Stage 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8` 顺序逐项核验：产物存在性、出口门禁结论、文件 SHA-256 一致性、以及是否被上游修订标记为 `Invalidated`；
   - 一律**从最早未通过或已失效的阶段恢复**（缺已核验文献矩阵/`refs.bib` 回 Stage 1；缺立项书回 Stage 2；缺协议回 Stage 3；缺有效 Stage 4 记录回 Stage 4），严禁跳级。
3. **路径 2 · 外部成熟材料基线反抽与审计补录**：
   - **共通前置门禁（必做，不可跳过）**：
     1. 反抽并补齐缺失的 `01_landscape_matrix.md` 与真实 `refs.bib`（缺文献基线须先补跑 **Stage 1**）；
     2. 补齐研究问题与方法/样本口径档案；
     3. 执行防泄漏审计与对应范式的 **Stage 5 独立 `verify` 及等价 `clean-replay`**；
     4. **禁止对既有已完成结果倒跑 Stage 2 候选选题投票或事后伪造 Stage 4 探针**；但若防泄漏审计或 Stage 5 复核暴露既有结果存在**硬缺陷**（数据泄漏、证明致命漏洞、数值违背不等式或复核不一致），必须立刻执行 Stage 5 硬缺陷禁行分支——回退 **Stage 3** 登记修订并按需重过 **Stage 4** 后重跑 **Stage 5**（若为不可消除的源数据硬伤，立即记录反证并熔断上报）。
   - **按材料成熟度精确分流**：
     - `path2_external_results`（外部既有结果，尚无完整初稿）→ **Stage 6（冻结账本 + 大纲/图表蓝图/符号表）→ Stage 7（出版级图表渲染目视 + 逆向起草 + 数字/引文双审计）→ Stage 8**；
     - `path2_external_draft`（外部已有完整初稿）→ **Stage 6（重建账本、核对符号表与图表蓝图）→ Stage 7（按账本修订主张与性质标签措辞、目视复查全部图表、完成数字与引文双审计）→ Stage 8**；
     - `path2_external_revision`（外部冷启动返修，或与登记哈希不匹配的返修件）→ 先完成 **Stage 6 基线账本重建与 Stage 7 原投稿数字/引文双审计基线**，再进入 **Revision Loop**；
     - **新增实验/证明/验证性主张规则**：以上三路均按当前阶段补做适用的 S1–S5，沿用旧核验须有同版本证据。仅当决定新增实验、新增证明或立新 `Confirmatory` 主张时，才对新增部分走 `Stage 2/3 → Stage 4 → Stage 5`。
   - **路径 2 的验证性质标签核验矩阵（按范式精确区分）**：

| 范式 / 子类型 | 核验判据 | 判定结果与下游标签 |
| :--- | :--- | :--- |
| **范式 A / C2** | 核验原预注册协议冻结时间戳是否**严格早于首次访问点**（A：首次查看最终测试集；C2：首次查看真实队列结局） | 时序可证且无泄漏 → 可保留 `Confirmatory`；缺失协议或无法证实访问时序 → 既有分析一律标为 `Exploratory`，新 `Confirmatory` 主张须经 Stage 3 新协议并在**此前从未检视的独立新数据**上重验 |
| **范式 C1（系统综述 / Meta）** | ① 先核验原预注册协议及冻结时间戳是否可证实；② 若有效，执行与 Stage 3–5 统一的**逐研究暴露核验**（排除协议冻结前**或试筛期**已检视结局/效应的研究，无论是否调整纳排标准，且**不因个别条目暴露而整批误降级未暴露研究**） | 无有效预注册 → 全量标为 `Exploratory`；有效预注册且剩余未暴露研究足以独立验证/合并 → Stage 5 分开报告未暴露子集 `Confirmatory` 与含暴露条目全量/敏感性 `Exploratory`；若全部已暴露或剩余未暴露研究不足以合并 → 显式记录“无合格未暴露验证集合 / 无法估计”并仅标为 `Exploratory` |
| **范式 B（纯理论 / 证明）** | 不受实证预注册时间戳约束，以 Stage 5 独立全证明链重证 / 形式化校验通过为准 | 标为 `Deductive / Verified` |
| **范式 C3（质性研究）** | 不套用实证统计的队列结局盲态或 `Confirmatory`/`Exploratory` 二分，以 Stage 5 全量编码一致率与原始来源三角映射复核为准 | 标为 `Interpretive` |

### 3.2 上游修订级联失效矩阵

任一上游发生变更时，必须按本表同步将受影响的下游阶段标记为 `Invalidated`，禁止沿用过期结论：

| 变更类型 | 强制回流入口 | 自动失效的下游阶段 | 关键说明 |
| :--- | :--- | :--- | :--- |
| 转投、用户新增或调整要求 | **Stage 0** 更新约束与工具实测 | 视影响按本表回流 | 重查新出口规范，延续适用的用户要求。重排篇幅或章节回 6，转写载体或改写正文回 7，纯封包变更重过 8 步骤 5。涉及科研内容时优先按更早入口处理 |
| 仅更换非核心引文、增删引用位置或改写引用语境 | **Stage 7** 重核受影响引文 | Stage 7、8 | 若改变查新依据、科学主张或需补证据，按下列对应入口处理 |
| Stage 1 文献矩阵或核心文献基线实质变更（影响查新格局、SOTA 基线或立项依据，如 `S2→S1` 回环或新增/替换核心对照文献） | **Stage 2**（重新查新评估立项书） | Stage 2、3、4、5、6、7、8 | 路径 2 补齐缺失文献基线时不倒跑 Stage 2 候选投票，仅核验既有 RQ/基线是否撞车或失效；**仅修正 `refs.bib` 中 DOI/卷期页码等纯引文元数据笔误而不影响查新、基线与立项依据的，不触发本行，走下方纯引文笔误 `7→8` 分流** |
| 变更或新增核心假设 | **Stage 2**（版本化追加立项书，保留原假设与证伪记录） | Stage 3、**Stage 4（必重过）**、Stage 5、Stage 6、Stage 7、Stage 8 | 无论在哪一阶段触发，核心假设变动一律强制重过 Stage 4 |
| 不动核心假设，但触及数据划分、样本口径、核心方法框架、Stage 4 通过标准，或发生模块回剪/新增贡献模块/审稿方法迭代/实现偏离冻结方法修复 | **Stage 3**（追加 `Protocol Amendment Log` 并升版 `vK→v(K+1)`） | **Stage 4（必重过）**、Stage 5、Stage 6、Stage 7（含方法执行一致性审计）、Stage 8 | 范式 A/C1/C2 复用已检视评估数据时须切入 `Exploratory` 轨（保留 `Confirmatory` 须此前未检视的独立新数据）；范式 B 沿用 `Deductive` 轨；范式 C3 沿用 `Interpretive` 轨；缺陷/泄漏修复无条件取代并作废旧结果；计入既有回环上限 |
| 不动核心假设且未触及划分/样本口径/核心方法/Stage 4 标准（如补充亚组、扩展编码维度或额外指标记录） | **Stage 3**（追加 `Protocol Amendment Log`） | Stage 5、Stage 6、Stage 7（含方法执行一致性审计）、Stage 8（Stage 4 保持有效） | **按范式定性**：仅范式 A/C1/C2 复用已检视评估数据时须显式标为 `Exploratory`；范式 B 沿用 `Deductive` 轨；范式 C3 基于既有质性材料的编码本扩展/补充编码沿用 `Interpretive` 轨（绝不误标为 `Exploratory`） |
| 仅在 Stage 5 补跑或重跑全量证据（不动核心假设与冻结协议，如 Stage 6/8/返修触发的 `5→6→7→8` 或修复实现 Bug 重跑） | **Stage 5**（产出新证据并过 `verify`/`clean-replay`） | Stage 6、Stage 7（含方法执行一致性审计）、Stage 8 | 必须重新冻结 `06_claim_evidence_ledger.md`、同步更新受影响图表正文与 `07_claim_citation_audit.md`（含 E 节），并重过 Stage 8；若触及已暴露数据重估按暴露锁更新资格 |
| Stage 8 或返修中涉及主张收窄、局限降调、性质标签或符号变更 | **Stage 6**（更新账本与符号表） | Stage 7、Stage 8 | 必须走完 `6 → 7 → 8`（重跑双审计与独立盲审） |
| Stage 8 或返修中仅涉及纯文本、图表版式、数字或引文笔误修正（不改变主张与证据口径） | **Stage 7**（更新正文/图表与双审计） | Stage 8 | 必须走完 `7 → 8` |
| Stage 8 步骤 5 终检发现纯元数据泄漏或零内容变动版式微调 | **Stage 8 步骤 5**（清理后重编译/重渲染） | Stage 8 步骤 5 全套终检（重编译、目视、篇幅与零改动只读终检） | 若清理波及正文内容/数字/引文退 `7→8`；波及结论/证据口径退 `6→7→8` |

### 3.3 需求变更与版本追踪

1. **只追加版本**。Stage 0 冻结原始要求及可回查的依据，逐项保留原话和验收口径，登记只读快照的 SHA-256。每次变更记入 `requirements/vN.json`，记录前版摘要、时间、来源定位、受影响 ID、旧值与新值、原因及失效范围。未涉及的有效条目继续适用。用户明确修改自己的要求或官方依据变更后才可调整对应硬要求。不得以改动后的配置、哈希或投票证明变更获准。
2. **处理冲突**。先尝试兼顾硬要求并调整默认项或偏好。若确实无法兼顾，列出冲突 ID、差额、备选方案和影响，按 §5.3 仅暂停待裁决部分。不得将用户偏好升级为期刊规定，也不得把未核实的推测记作用户要求。
3. **按影响失效**。每版记录主源 → 衍生文件 → 审查与交付清单的依赖。变更前核对第二节哈希，变更后将受影响的产物、检查与审稿结论标为 `Invalidated`，追溯 §3.2 最早入口。复验后才可更新绑定。原版及失败证据保留，严禁把旧票移给新文件。

### 3.4 论文项目的五项自动化检查

下表 S1–S5 是检查编号。状态文件中 `S2→S1` 等回环仍表示阶段流转。在目标项目的 `scripts/` 下按下表生成并运行适用脚本。已有等效工具可由同名入口调用，保留原实现。续跑、接手外部稿和返修时，在首次使用证据前补齐对应检查。不得虚构历史审批、实验或审查记录。

| 编号与项目入口 | 触发时机 | 输入与最低验收要求 |
| :--- | :--- | :--- |
| S1 · `scripts/check_requirements.py` | Stage 0 建档、每次变更、Stage 6 规划、7–8 验收 | 从原始来源和有效变更重建要求，逐项比对现行配置、检查器实际阈值与计数方法。对数值阈值测试边界及两侧样例，终验独立读取交付物实测。未授权修改即 `FAIL`，同时修改规格和脚本也须检出。 |
| S2 · `scripts/verify_paper_examples.py` | 含算例、反例或可计算关键结论时，Stage 5 建断言，7–8 对照现稿重跑 | 从主文与补充材料独立列出应检项目，按稳定 ID 对照公式、条件、输入、预期、容差和实际执行的断言。条件或参数变化即失效重验，终验重跑全部算例。逐项给出位置、误差和覆盖数。漏项、参数错配、未执行断言或超差均为 `FAIL`。 |
| S3 · `scripts/verify_references.py` | Stage 1 建库，Stage 7 改稿或换引文，Stage 8 全稿复查 | 以文献标识和引用位置比对前后版本，输出新增、删除、替换、语境变化及待精读项。双向核对正文、补充材料与最终参考文献表（独立于调研库），检查字段、重复、频次、年份分布和有效核验覆盖率。条目及语境均未变才可复用核验记录。来源错配、原文不支持或漏核新增引用均为 `FAIL`。 |
| S4 · `scripts/verify_cross_format.py` | Stage 0 定基准，7–8 多格式生成、指定对象、审稿和重建时 | 依 [载体手册](domain-and-format-adapters.md) 自动提取内容与编号，逐项映射主源与交付件，核对对象类型、内容差异和受审哈希。单一载体仍须核对受审版本。缺失、未授权差异或过期审稿引用均为 `FAIL`。 |
| S5 · `scripts/verify_delivery.py` | Stage 5 记录复现依赖，Stage 8 步骤 5 有交付包时 | 以预定交付清单、SHA-256 校验文件和实际成包文件为输入，按 [下册](stages-evidence-to-draft.md) 步骤 5 从空目录解压、验哈希并执行约定的包内复验。修改受检文件的临时副本应当触发失败。 |

每次执行在 `audit/<版本>/` 留存逐项结果，包含输入哈希、检查命令、对象 ID 与位置、预期、实测、差异和证据。脚本只能判定可计算部分，原文立场、证明、数学等价、可编辑性与渲染须由 Agent 另附实读或实测记录。修改检查器后补跑一个应通过和一个应失败的对照，复验受影响项目。

- `PASS` 表示本次范围内证据齐全且符合要求。`FAIL` 表示已发现错配、缺件或违反要求。未执行、无法解析或证据不足标 `UNVERIFIED`。确实不适用标 `N/A` 并说明理由。
- 预检只判当前步骤，不能预填终验结果。硬要求或适用必检项存在 `FAIL` / `UNVERIFIED` 时，检查入口返回非零，按 §3.2 回流或补核，禁止标记 `FIRST_DRAFT_READY`。可选项和偏好单列未达原因。禁止用空清单、脚本退出码或文件数量代替逐项证据。

---

## 四、多子代理跨厂商投票协议（Multi-Agent Voting）

### 4.1 适用范围与绝对禁区

- **适用议题**：候选主/备选课题择优、互斥方法或架构路线选型、Kill-Test 或 Stage 5 证伪后的回环路径择优、叙事主轴与主次图表取舍、重大模拟审稿整改路径分歧。
- **严禁投票的禁区（用户指定项与客观硬约束）**：目标出口（投哪里）与研究范式/子类型必须由用户指定（未提供时向用户确认），输出载体默认 Word DOCX 且默认使用 Microsoft Word 软件；匿名模式、页数/字数上限、伦理批准/豁免批件、受限数据使用授权，以及任何实证数据/统计结果的真伪——**必须凭用户明确指定、真实文件、官方规范或独立核验查证，严禁用投票替代**。

### 4.2 席位配置与投票前冻结静态排序键

1. **跨提供方席位**：按分歧复杂度与风险自主并行派发 **3–128 个（至少 3 席、最多 128 席）跨提供方独立只读子代理**，必须覆盖 GPT / Gemini / Claude（遵循 [`../model-routing.md`](../model-routing.md)，禁 `fable 5.2`）；**优先奇数席**以减少平票。常规分支使用轻量模型（`low` 档），高风险方向/方法/统计大决策使用高推理模型（`high` 档）。
2. **预冻结唯一静态排序键**：发起投票前，主线程必须按统一客观先验维度 **「可证伪性优先 → 可复现性优先 → 实现/方法低复杂度优先」** 为全部候选赋予唯一且不可更改的静态编号（`A < B < C < ...`），并在发题前先落盘写入 `PIPELINE_STATE.md` 与投票简报。

### 4.3 中立投票简报模板（发送给每个投票子代理）

```text
你是独立只读投票席位，仅依据下方客观约束与候选方案做一次互斥裁决。
- 严禁修改任何工作区文件。
- 投票简报不含任何倾向暗示；候选编号（A, B, C...）仅作静态标识。

[议题] <1 句客观陈述>
[已冻结硬约束] <范式、数据/算力/出口/证据边界等客观条件>
[候选列表（预冻结静态编号）]
- A: <核心机制、已知证据、风险与成本>
- B: <核心机制、已知证据、风险与成本>
- C: <核心机制、已知证据、风险与成本>

请严格按以下两行格式输出（不得弃权、不得多选、不得发明新候选）：
VOTE: <单一候选编号，如 A>
RATIONALE: <不超过 3 句的客观理由>
```

### 4.4 缺席/无效票处理与法定门槛（严守容错授权边界）

解析各席位输出时，未返回合法 `VOTE: <已冻结编号>`、异常退出或超时的席位记为无效/缺席：
1. **当 `fault_tolerance_authorized == false`（`paper-pipeline` 默认态）**：
   - **严禁静默换模补席，亦严禁忽略失败席位直接用残缺票数拍板**；
   - 若超时挂起，先执行 `task_cancel` 清理该子代理；
   - 立即保留原模型名、失败/超时原因与其余席位已有有效票，更新 `PIPELINE_STATE.md` 为 `PAUSED_BLOCKED` 并暂停上报用户。
2. **仅当 `fault_tolerance_authorized == true`（用户已明确授权本流水线容错接力）**：
   - 对异常或超时席位执行 `task_cancel`，按 **`Gemini → Claude → GPT`** 优先级选取当前实时可用、合规（非 `fable 5.2`）且尽量不与同轮其余席位重复的模型补席重投（**单席最多补 1 次**，在投票账本与汇报中显式标注 **“替代模型结果”**）；
   - 补席耗尽后核验法定门槛：**至少 3 张合规有效票且覆盖 ≥2 个不同提供方**；
     - 满足法定门槛 → 完整记录缺席席位原因后，以全部有效票数 `N_valid` 进入计票；
     - 低于法定门槛 → 立即熔断暂停，落盘 `PIPELINE_STATE.md` 并上报用户。

### 4.5 完整确定性计票与决选算法

记合规有效票总数为 $N_{\text{valid}}$，严格过半阈值为 $\lfloor N_{\text{valid}} / 2 \rfloor + 1$：

1. **首轮直选**：若存在候选得票 $\ge \lfloor N_{\text{valid}} / 2 \rfloor + 1$ → 直接胜出并采纳。
2. **无过半时的确定性 2 强决选**：若无任何候选达到严格过半（包括偶数有效票下 2 候选首轮平票）→ 将全部候选严格按 **`(有效得票数 DESC, 预冻结静态编号 ASC)`** 排序，唯一无歧义地截取**前 2 名**，发起**至多 1 轮 2 选 1 决选投票**（新建独立只读席位，沿用相同的中立格式、法定门槛与容错授权规则）。
3. **决选平票终裁**：若 2 选 1 决选仍出现平票（仅偶数有效票可能，如 `2–2`）→ 自动选定两者中**预冻结静态编号更小者（`A < B`）**胜出，并在 `PIPELINE_STATE.md` 记明“决选平票，按预冻结先验编号终裁”及双方核心权衡。
4. **Stage 2 主课题 + 备选课题双产出的唯一确定性规则（发题前固定，不临时二选一）**：
   - 若筛选后**合格候选 = 0** → 直接触发 `S2→S1` 回环（不发起投票）；
   - 若筛选后**合格候选 = 1** → 不发起互斥投票，直接确认该候选为主课题，并显式登记“无合格备选课题”（不强行凑数）；
   - 若**合格候选 ≥ 2** → 执行上述唯一主课题投票（至多 1 轮首轮 + 1 轮 2 强决选）确定主课题；备选课题不另发补充投票，严格按以下唯一规则自动确定：
     - **触发过 2 选 1 决选时**：决选落败者直接作为唯一备选课题；
     - **首轮直接决出主课题时（未进决选）**：剔除主课题后，对剩余全部合格候选按**首轮 `(有效得票数 DESC, 预冻结静态编号 ASC)`** 排序取第 1 名作为唯一备选课题（例如首轮 `A:3, B:1, C:1` → 主课题 `A`，剩余 `B(1), C(1)` 按编号 `B < C` 唯一确定备选 `B`）。

**典型票型确定性示例（更大席位数 $N \le 128$ 同理适用）**：

| 场景（有效票型） | $N_{\text{valid}}$ 与过半阈值 | 确定性执行动作 |
| :--- | :--- | :--- |
| 3 席 `A:2, B:1, C:0` | $N=3$，阈值 `2` | `A` 严格过半，直接胜出 |
| 3 席 `A:1, B:1, C:1` | $N=3$，阈值 `2` | 无过半 → 按 `(得票 DESC, 编号 ASC)` 选 `A` 与 `B` 进入 1 轮 2 选 1 决选 |
| 4 席 `A:2, B:1, C:1` | $N=4$，阈值 `3` | 无过半 → `A(2)` 第 1，次名 `B(1)` 与 `C(1)` 按编号升序取 `B` → `A` 与 `B` 进入 2 选 1 决选 |
| 4 席决选 `A:2, B:2` | $N=4$，阈值 `3` | 决选平票 → 按预冻结编号 `A < B` 裁定 `A` 胜出并写入账本 |
| 5 席 `A:2, B:2, C:1` | $N=5$，阈值 `3` | 无过半 → `A(2)` 与 `B(2)` 进入 1 轮 2 选 1 决选（5 席奇数决选必出胜者） |

---

## 五、容错授权边界、超时判定、自愈与有界回环预算

### 5.1 容错换模授权边界（与总控及模型路由三方对齐）

- **`paper-pipeline` 本身不内置容错换模授权**：本流水线内部联动的 `/w9-swarm`、`/w9-multi-agent-review` 与方案投票**均不自动继承换模授权**。
- **异常与超时判定阈值（严格按波次性质区分，与 [`../model-routing.md`](../model-routing.md) 第 4 节对齐）**：
  - **通用异常判定（全任务适用）**：异常退出、未读取完整证据、陷入阻塞、触发运行安全约束（同一错误重试 2 次即停）或未按约定格式返回；
  - **评审 / 投票 / 同质并行波次**（如 Stage 8 模拟审稿、多子代理投票、同质文献并发检索）：沿用 [`../model-routing.md`](../model-routing.md) 第 4 节公式——设首个返回耗时为 $T_1$，若超过 $\max(2 \times T_1,\ T_1 + 60\text{s})$ 或达到 **180 秒硬上限**仍未返回，即判定超时；
  - **异质长耗时执行切片**（如 Stage 5 实验/证明/重放、Stage 7 长章节起草等）：**严禁套用上述相对首个返回者或 180 秒短波次公式**，以免短切片误杀正常长任务；须在派发前按切片工作量登记独立停滞/超时预算，仅在明确报错或超过该切片独立预算且无进展时判定异常/挂起；
  - 无论是否授权容错，确认挂起/超时后均先执行 `task_cancel`（不用 `t3_thread_interrupt`）止损防资源泄漏。
- **默认行为（`fault_tolerance_authorized: false`）**：
  - 严禁在同一失败模型上盲目原样重试；
  - 严禁静默切换其他模型接力；
  - 执行 `task_cancel` 清理挂起子代理后，完整保留原模型名、错误/超时原因与已完成进展（写入切片须核查是否留有半成品），落盘 `PIPELINE_STATE.md` 并立即暂停上报用户。
- **显式授权接力（`fault_tolerance_authorized: true`）**：
  - 仅在用户明确授权本流水线容错接力时启用；
  - 通过 `task_cancel` 终止原任务后，写入型切片接力前须先核查并清理半成品脏改动；
  - 按 **`Gemini → Claude → GPT`** 优先级切换另一实时可用、合规（非 `fable 5.2`）且尽量不与原失败模型及同轮其余席位重复的高质量模型接力，同步累加 `PIPELINE_STATE.md` 的 `authorized_slice_replacements["<slice_id>"]`，并在状态文件与最终汇报中显式标注 **“替代模型结果”**、原模型及替换原因。
- **与独立直接调用的区别**：仅当用户**直接显式发起**独立 `/w9-multi-agent-review`（专职巡检门禁）或已显式授权容错的独立 `/w9-swarm` 时，才按各自独立技能的授权规则执行，不反向赋予 `paper-pipeline` 自动换模权。

### 5.2 全部预算上限一览

| 机制 | 预算上限 | 耗尽后的确定性动作 |
| :--- | :--- | :--- |
| 同类工程 / 环境 / 编译报错单点自愈（未产出有效结果前） | **3 次 / 错误点** | 停止重复修补，输出根因堆栈与阻塞诊断并暂停上报（与 Stage 4 `Engineer` 互斥，禁双向挪用） |
| Stage 4 `Engineer` 白名单有界工程修调（跑通且 Kill-Test 全过后） | **单协议 2 轮 / 同假设累计 3 轮 / 全局 4 轮** | 回环 `S4→S3→S4` 不重置累计与全局上限；耗尽仍未达标强制转 `Bad`，按 Stage 4 跨厂商投票走 `FAIL_BACKTRACK_S2/S3`（科学回环亦耗尽则按 §5.3 #5 熔断上报） |
| 单条显式科学回环边（如 `S4→S3→S4`、`S5→S3→S5` 等） | **2 次 / 回环边** | 禁止第 3 次同类回环，落盘现状与反证后熔断上报 |
| Stage 8 模拟审稿整改闭环 | **2 轮** | 若第 2 轮新席位盲审仍有未清零 Fatal/Major，标记阻塞上报，绝不强行封包 |
| 单次多子代理投票的决选轮次 | **1 轮** | 决选仍平票则按预冻结编号升序终裁 |
| 已授权容错下的模型替换（执行/评审切片） | **2 次 / 切片** | 耗尽上限或当前已无合规可用替代模型时停止替换，保留原模型与所有尝试日志并暂停上报 |
| 已授权容错下的投票补席 | **1 次 / 席位** | 补席耗尽或无合规可用替代模型后，满足法定门槛（`≥3` 票且 `≥2` 厂商）则计票，否则熔断上报 |

### 5.3 唯一允许暂停熔断的硬边界与上报格式

仅当触发以下硬边界之一时允许中断全自动推进：
0. Stage 0 启动时用户尚未指定**研究题目/主题**、**目标出口（投哪里）**或**研究范式/子类型**（必由用户指定，严禁投票代选），暂停询问确认；
1. 缺少外部私有数据、账号凭据或受限硬件权限；
2. 缺失可核验的有效伦理批准/豁免批件或受限数据使用授权（触发 Stage 0 客观合规硬约束，立即暂停受其约束的步骤）；
3. 未获用户容错授权下发生子代理失败/超时；或已获容错授权但当前已无合规可用替代模型、任一非投票执行/评审切片耗尽替换上限（2 次）仍失败，或投票补席后仍低于法定门槛；
4. 涉及对外投稿提交、删除源数据或公开发布等不可逆操作；
5. 耗尽工程自愈（3 次）、单条科学回环（2 次）或 Stage 8 模拟审稿（2 轮）预算仍无解，或在 Stage 5 发现不可消除的源数据硬伤。
6. 经尝试仍无法兼顾的硬要求或缺少决定验收结论的用户信息，按 §3.3 仅暂停受影响步骤，独立工作继续。

**暂停时必须落盘并向用户交付的阻塞诊断报告模板**：

```markdown
## PIPELINE PAUSED — 阻塞诊断报告
- **当前阶段与已通过最近阶段**：<Current Stage> / <Last Passed Stage>
- **触发的硬边界类别**：<上述 0–6 之一>
- **具体阻塞事实**：<精确文件路径、错误日志、原失败模型与原因，或缺失批件名称>
- **已完成并落盘的产物**：<列出路径与 SHA-256，确认状态已写入 PIPELINE_STATE.md>
- **解除阻塞所需的最小用户输入**：<给出 1–3 个明确可执行选项；解除后从何阶段无缝续跑>
```
