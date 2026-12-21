# 科研流水线阶段操作手册（上）：Stage 0 – Stage 4（发现到探针）

- **单一真源（SSOT）声明**：本手册隶属于 [`../../playbooks/paper-pipeline.md`](../../playbooks/paper-pipeline.md)，并与状态机与投票规范 [`automation-protocols.md`](automation-protocols.md) 配套使用；任何流程口径、投票规则、访问锁与容错边界冲突一律以主干 Playbook 为准。
- **关联规范**：
  - 状态机、双轨切入、投票与硬暂停契约：[`automation-protocols.md`](automation-protocols.md)
  - 多模型路由与禁 `fable 5.2` 红线：[`../model-routing.md`](../model-routing.md)
  - 弹性多子代理编排：[`../../../w9-swarm/SKILL.md`](../../../w9-swarm/SKILL.md)
  - 核心原则：[`../../principles/evidence-boundary.md`](../../principles/evidence-boundary.md)、[`../../principles/model-the-domain.md`](../../principles/model-the-domain.md)、[`../../principles/fix-root-causes.md`](../../principles/fix-root-causes.md)

---

## Stage 0：启动与资产盘点（`00_intake_spec.md`）

### 1. 只读环境与既有资产盘点清单
- **算力与存储**：CPU/GPU 型号与显存、可用磁盘空间、只读环境探测（不预装无关依赖）。
- **工具链可用性**：**默认优先检查本机 Microsoft Word 软件可用性**（Word DOCX 默认域刷新、排版渲染与 PDF 导出工具）；并按需探测 Python/R/Julia、LaTeX（`pdflatex`/`xelatex`/`lualatex`/`bibtex`/`biber`）、Pandoc、PDF/DOCX 渲染与元数据检查工具（如 `pdfinfo`、`pdftoppm`、`python-docx`）、理论校验工具（`sympy` / `lean`）。
- **既有材料清点**：清点代码、数据集、预注册协议、笔记、`refs.bib`、实验输出、既有初稿或审稿意见文件并登记入 `PIPELINE_STATE.md`。对无访问限制的既有文件直接计算 SHA-256；**凡受伦理批件或受限数据使用授权约束的数据集，须先完成伦理批准/豁免与数据授权核验后方可读取内容并计算 SHA-256**（未核验前仅登记路径与待授权阻塞状态）。
- **拆解外部方案**。保留原始版本。逐条记录用户、导师、旧稿或附件中的原话与位置，分成已确认的研究或交付约束、待核实的文献归属及转述、数学命题或算法步骤、待验证的研究假设。分别交给下方需求表、Stage 1 原文核对、Stage 2–5 独立查新与验证。指定采用一种方法不等于其来源、正确性或创新性已经证实。

### 2. `00_intake_spec.md` 标准化模板

```markdown
# 00_intake_spec

## 1. 环境与工具链盘点
- hardware_summary: <CPU / GPU / 显存 / 磁盘>
- available_toolchains: <Python / LaTeX / Pandoc / PDF渲染器 / SymPy / Lean / R 等实测结果>
- existing_assets:
  - `<相对路径>`: `<用途摘要>` (SHA-256: `<sha256 | PENDING_CLEARANCE_DO_NOT_READ>`)

## 2. 研究定位项（题目/主题、目标出口与范式必由用户指定；载体默认 Word + Microsoft Word 软件）
- research_topic: <用户给定的研究题目或主题> (source: user)                       # 必须由用户指定；未提供时暂停询问
- target_venue: <顶会 / SCI / 中文核心 / 学位论文 / 系统综述出口> (source: user)   # 必须由用户指定；未提供时暂停询问，严禁投票代选
- paradigm_and_subtype: A | B | C1 | C2 | C3 (source: user)                       # 主范式必须由用户指定；未提供时暂停询问，严禁投票代选
- output_format: docx | latex | markdown (default: docx)  # 主载体，逐件交付要求另列
- docx_app: microsoft_word (default: microsoft_word)                              # Word 载体默认使用本机 Microsoft Word 软件渲染与导出
- language: zh | en (source: user | venue_default)

## 3. 客观合规硬约束（严禁投票猜测；必须凭真实文件或出口官方规范查证）
- anonymity_mode: double_blind | single_blind | open_review | thesis_named
  - verification_source: <目标出口官方投稿指南 URL / 规范文件>
- page_word_limit: <官方限制及适用条款，未规定或待核实须分别标注，另列用户上下限>
  - verification_source: <目标出口官方规范来源>
- restricted_data_authorization: VERIFIED(<授权文件路径>) | NOT_APPLICABLE | MISSING_BLOCKED
- ethics_approval_or_exemption: VERIFIED(<批件/豁免文件路径及编号>) | NOT_APPLICABLE | MISSING_BLOCKED
  > 硬阻塞规则：凡涉及须伦理审查（人体/临床/受试者等）或须授权访问的受限数据/研究，若缺失可核验的有效伦理批件/豁免证明或受限数据使用授权文件，必须立即暂停受其约束的步骤并按 automation-protocols.md 第五节 §5.3 #2 上报，严禁投票替代核验。

## 3.1 用户需求与约束清单
- requirements_version: <requirements/v1.json、SHA-256、来源索引>

| ID | 类别 | 原话与来源位置、日期 | 适用对象与范围 | 上下限、单位与计量方法 | 验收阶段与证据 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R-01 | 官方硬规 / 用户硬要求 / 用户偏好 / 执行默认项 | <条款或消息> | <主文、附录等> | <含等号与否、工具、纳入与排除项> | <阶段及核验方式> |

| 主源与版本 | 目标文件及用途 | 关联要求 ID | 模板、编辑器、对象类型 | 约定差异 | 试制结果位置 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| <主源或补充材料、版本与哈希> | <DOCX、TeX、PDF、MD 等逐件列> | <R-…> | <如公式可编辑方式> | <如分页> | <实测记录> |


## 4. 切入路径与版本路由结论（按 automation-protocols.md 第三节 §3.1 判定）
- entry_mode: path1_fresh_or_resume | path2_external_results | path2_external_draft | path2_external_revision | verified_native_revision
- verified_hash_summary: <既有材料与 PIPELINE_STATE.md / 账本哈希核对结果>
- next_stage_to_execute: <Stage 1 / Stage X / Revision Loop / PAUSED_BLOCKED（上报阻塞事实与受影响步骤）>
- fault_tolerance_authorized: false   # 默认 false；仅用户显式授权时为 true
```

按 [自动化协议](automation-protocols.md) §3.3–3.4 建立 S1 基线。字、词、字符、页数分别计量，记录计数工具与版本，逐项明确摘要、图表题注、公式、参考文献和附录是否计入。要求并存时分别验收。转投重新核对官方条款。新稿尚无文件时先登记计划路径，首次生成后再补实测哈希。按 [载体手册](domain-and-format-adapters.md) 第二节做 S4 样件试验。


### 3. Stage 0 出口门禁核验
- [ ] 环境工具链可达且已有资产盘点完成（无访问限制文件均已入账 SHA-256；受伦理批件或数据授权约束且尚未完成核验的待授权资产先以 `PENDING_CLEARANCE_DO_NOT_READ` 完成盘点、不得阻断无关前置步骤，待授权核验后再读取并补算哈希）；
- [ ] 目标出口与研究范式已由用户明确指定（未提供则已询问确认，未投票代选），载体已锁定（默认 Word DOCX + Microsoft Word 软件可用），客观合规硬约束全部凭真实文件或官方规范核实（受伦理批件或数据授权约束的步骤须有效文件齐备方可放行）；
- [ ] S1 已核对有效要求与来源，适用的 S4 编辑、渲染及导出路径已有实测证据。冲突或工具缺失只阻断受影响步骤。
- [ ] `PIPELINE_STATE.md` 与项目目录骨架初始化完成，切入路径与下一执行阶段无歧义锁定。

---

## Stage 1：前沿侦察与缺口定位（`01_landscape_matrix.md` & `refs.bib`）

### 1. 时间倒序分层精读（≥100 篇）与零幻觉元数据核验
- **时间梯度检索顺序（硬要求）**：围绕用户在 Stage 0 给定的 `research_topic`，严格按 **「近 1 年 → 近 2 年 → 近 3 年 → ……」** 由近及远逐年递推检索与阅读（先吃透最近 1 年最新进展与刚发表的 SOTA，再向近 2 年、近 3 年及更早经典奠基文献扩展）。
- **阅读量硬下限（≥100 篇）**：去重并完成元数据核验后，**累计阅读并整理至少 100 篇真实论文**（若极窄细分主题客观存量不足 100 篇，须通过同义词扩展与直接上下游邻域补齐；若穷尽各库后仍客观不足 100 篇，须附完整检索日志上报用户确认，**严禁编造或注水凑数**）。
- **弹性并发切片**：按 **时间窗口（近 1 年 / 近 2 年 / 近 3 年 / 更早）× 数据库/子方向**（arXiv / Semantic Scholar / OpenAlex / PubMed / Crossref / 本地文献库）联动 [`../../../w9-swarm/SKILL.md`](../../../w9-swarm/SKILL.md) 按复杂度自主派发 **3–128 个（至少 3 个、最多 128 个）**合规只读子代理并行检索、精读与结构化提取，主线程负责全局去重、总数核对与跨时间层综合整理（模型红线与容错边界见 [`../model-routing.md`](../model-routing.md) 与 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1）。
- **逐条元数据真伪核验（零幻觉底线）**：
  - 每条收入 `refs.bib` 的文献必须核实真实作者列表、发表年份、准确标题、期刊/会议名与可解析标识（DOI / arXiv ID / PMID / ISBN，灰色文献须标明可复核的本地归档或官方公开出处）；
  - 无法核实的疑似幻觉条目一律标为 `UNVERIFIED_REJECTED` 并丢弃，严禁写入 `refs.bib` 或计入 100 篇计数。
- **外部方案与关键引用逐项溯源（S3）**。建立可更新的核验记录，以稳定标识关联 `refs.bib`，补齐适用的卷期、页码或文章号、原文来源和核验依据。核对附件实际题名、作者、版本和标识，记录错配、缺件与替换依据。将每个关键转述对应到原文页码、公式、定理、算法或稳定段落，记录原文条件、支持范围与核验结论。只有摘要或元数据时，未读到的细节记 `UNVERIFIED`，不得据此署名归因、认定空白或宣称复现。按用户要求留存原页截图。
- **目标期刊同行对标池筛选（可选，供 Stage 6 & Stage 8 对标）**：从已完成元数据核验的精读库中，按目标出口 `target_venue`（或同级相近出口）筛选近 1–2 年、**同细分领域、同研究范式**的代表性已发表/录用论文，建立**独立对标池**（建议 5–10 篇；若存在公开最佳论文/顶档代表作可另标为可选高标锚点）。严禁用未评审预印本、无关领域或未核验论文凑数；若本地留存对标全文，须与 `experiments/full/`、`proofs/`、`synthesis/` 及投稿交付包物理隔离；无合适参考论文时如实登记跳过，不阻断 Stage 1 放行。

### 2. `01_landscape_matrix.md` 标准化模板

```markdown
# 01_landscape_matrix

## 1. 检索主题、来源日志与时间层统计（合计 ≥ 100 篇，由近及远）
- research_topic: <用户给定的题目/主题>
- total_verified_papers: <N >= 100>

| 时间层（由近及远） | 年份区间 | 已核验精读篇数 | 核心演进趋势摘要 |
| :--- | :--- | :--- | :--- |
| **近 1 年** | `<YYYY-1 ~ YYYY>` | `<N1>` | `<最新突破与主流热点>` |
| **近 2 年** | `<YYYY-2 ~ YYYY-1>` | `<N2>` | `<关键转折与方法成熟>` |
| **近 3 年** | `<YYYY-3 ~ YYYY-2>` | `<N3>` | `<核心范式建立>` |
| **更早（奠基/扩展）** | `<= <YYYY-3>` | `<N4>` | `<经典基准与源头理论>` |

| 数据库 / 文献源 | 检索主题 / 检索式 | 时间跨度 | 检索日期 (UTC) | 有效去重收录条数 |
| :--- | :--- | :--- | :--- | :--- |
| `<arXiv / OpenAlex / PubMed / ...>` | `<query>` | `<YYYY-YYYY>` | `<YYYY-MM-DD>` | `<N>` |

## 2. 按时间层整理的论文精读总表（近 1 年 → 近 2 年 → 近 3 年 → ……，覆盖全部 ≥ 100 篇）
| 序号 | 时间层 | 年份 | BibKey | 标题（简要） | 核心方法 / 发现 | 主要局限 / 缺口线索 | 标识 (DOI/arXiv/PMID) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `1` | `近 1 年` | `2026` | `@key2026` | `<title>` | `<core idea & finding>` | `<limitation>` | `<id>` |

## 3. 代表性 SOTA 与基线对照矩阵
| BibKey | 年份 | 核心路线 / 方法 | 数据集或理论/研究场景 | 主要优势 | 文献实证的失效边界 / 局限 | 开源代码 / 数据 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `@key2026` | `2026` | `<method>` | `<setting>` | `<strength>` | `<documented limitation>` | `Yes (<url>) / No` |

## 4. 结构性 Research Gap（2–4 项，区分真缺口与低价值增量拼接）
### Gap-1: <简明标题>
- **文献证据支撑**：`@key1`, `@key2`（逐条说明原文暴露的共同瓶颈）
- **为何是结构性真缺口**：<指出底层假设、理论边界、数据机制或方法结构性缺陷，而非简单堆模块>
- **可证伪检验方向**：<可被实验、证明或系统证据推翻的验证切入点>

## 5. 目标期刊同行对标池（可选，供 Stage 6 与 Stage 8 对标）
- peer_benchmark_pool_status: `READY(<N篇>)` | `SKIPPED(<无合适同领域同范式已发表论文或用户跳过>)`

| BibKey | 年份 | 目标出口 / 档位（标准对标 / 可选顶档锚点） | 对应研究范式 | 全文可得性与本地隔离路径（不入正式证据与交付包） | 纳入理由（同细分领域与任务可比性） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `@peer2025` | `2025` | `<Target Venue · 标准 / 最佳论文>` | `<A/B/C1/C2/C3>` | `<OA/本地只读隔离路径>` | `<同领域、同范式、发表已核验>` |
```

### 3. Stage 1 出口门禁核验
- [ ] 围绕用户给定的题目/主题，按 **近 1 年 → 近 2 年 → 近 3 年 → ……** 倒序时间分层完成去重后 **≥ 100 篇**真实论文精读与系统整理（极窄领域客观存量不足时已附穷尽日志并经用户确认）；
- [ ] `refs.bib` 中每条文献元数据 100% 可核实溯源，S3 已标明关键转述的原文位置与支持边界；
- [ ] 至少提炼出 1 个有直接文献证据支撑的清晰结构性 Gap。

---

## Stage 2：假设冻结与选题立项（`02_hypothesis_charter.md`）

### 1. 候选课题构造、防撞车筛查与确定性定案
1. 基于 `01_landscape_matrix.md` 构造 **2–4 个具体、可证伪的候选课题**，逐项执行防撞车核查（检索最相近工作并显式写明不可替代差异）与可行性审计（数据可达性、算力/时间预算、理论或实证可验证性），剔除撞车或不可行项；
   - 对每个候选独立写清“最近工作已做到什么、本方案具体新增什么、何种结果足以推翻这项差异”。分别核实相关工作是否存在和贡献是否新颖。数学断言先尝试最小反例，再检查是否退化为已有方法或只是等价重述。已有部分归还原作者，无法成立的创新点删去或缩小范围。路径 2 仅核对既有主张，不补造选题投票。
2. 发起定案前，对全部合格候选按客观先验维度 **「可证伪性优先 → 可复现性优先 → 低复杂度优先」** 赋予不可更改的静态编号（`A < B < C ...`）；
3. 严格按主干 Playbook Stage 2 与 [`automation-protocols.md`](automation-protocols.md) §4.5 #4 的唯一确定性规则定案：
   - **0 个合格候选** → 触发 `S2 → S1` 回环（单边上限 2 次），扩大或切换问题域重新侦察；
   - **仅剩 1 个合格候选** → 免互斥投票，直接立为主课题并显式登记 `fallback_topic: 无合格备选课题`（不强行凑数）；
   - **合格候选 ≥ 2 个** → 按 [`automation-protocols.md`](automation-protocols.md) 第四节发起 **3–128 席（至少 3 席、最多 128 席，自主判断）高推理跨厂商子代理投票**，确定性定出唯一主课题与 1 个备选回退课题。

### 2. `02_hypothesis_charter.md` 版本化模板（追加修订，严禁静默覆盖）

```markdown
# 02_hypothesis_charter

## 版本历史（追加记录，保留原假设与证伪证据）
| Charter Version | Freeze UTC | Trigger | Primary Topic | Status (`ACTIVE` / `SUPERSEDED_BY_vK`) | Superseding / Falsification Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `v1` | `<UTC>` | `Stage 2 初始立项` | `<ID: 标题>` | `ACTIVE` | `-` |

## 候选筛查与防撞车汇总（v1）
| Frozen ID | 候选标题 | 对应 Gap | 最相近文献与核心差异 | 数据/算力/可验证性审计 | 筛查结果 (`QUALIFIED` / `REJECTED`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `A` | `<title>` | `Gap-1` | `<@closest + 差异>` | `<评估>` | `QUALIFIED` |
| `B` | `<title>` | `Gap-2` | `<@closest + 差异>` | `<评估>` | `QUALIFIED` |

## 冻结主课题档案（v1；后续升版须追加 `v2`/`v3` 独立区块，严禁覆写旧版区块）
- **关联投票记录**：`V-xx`（若仅 1 个合格候选则填 `N/A — 单合格候选免投票`）
- **核心研究问题（RQ）**：<1–2 句清晰、无歧义的研究问题>
- **可证伪核心假设（Core Hypotheses）**：
  - `H1`: <可被客观证据推翻的具体命题>
- **预期核心贡献**：<1–3 条有边界的贡献陈述>
- **成败双边判据**：
  - **支持判据**：<达到何种可核验信号/定理/统计结果即支持 `H1`>
  - **证伪判据**：<出现何种结果即明确证伪 `H1`，触发回环或阴性降调>
- **主要风险与前置边界**：<关键失效假设与约束>

## 备选回退课题
- **备选方案**：`<ID: 标题>`（或显式登记 `无合格备选课题`）
```

> **版本化铁律**：下游任意阶段（Stage 4 / 5 / 6 / 8 / Revision Loop）凡需**变更或新增核心假设**，必须回到 Stage 2 追加 `v2`/`v3` 区块并保留旧版假设与证伪证据，同步触发 [`automation-protocols.md`](automation-protocols.md) 第三节 §3.2 级联失效（**强制重过 Stage 4**）。

### 3. Stage 2 出口门禁核验
- [ ] RQ 与核心假设明确可证伪，与现有 SOTA 差异有原文依据并留存反例尝试与裁决；
- [ ] 具备清晰“支持 / 证伪”双边判据，主/备选定案流程与 `PIPELINE_STATE.md` 投票账本一致。

---

## Stage 3：方案设计与验证 / 审计协议（`03_method_and_protocol.md`）

### 1. 协议轨分派与事件溯源访问锁
- **协议轨标识（与主干 Stage 3 严格一致）**：
  - `Confirmatory`（事前预注册轨）：仅适用于范式 `A / C1 / C2`，且对应未暴露评估数据（A 最终测试集、C1 未暴露研究集合、C2 真实队列结局）在协议冻结前与探针/试筛期均未被检视（日志可核验为 `UNACCESSED`，或针对全新独立数据）；
  - `Exploratory`（事后修订与探索审计轨）：适用于范式 `A / C1 / C2` 在**新建或修订协议/假设/亚组/终点**时复用已暴露或访问时序不可证（`pre_freeze` / `pilot` / `UNKNOWN`）评估数据的情形——包括 Stage 5+ / 返修修订，以及 Stage 5 前因历史已暴露、访问日志缺失或探针期暴露而复用既有数据（**不影响原有效预注册协议下不改口径的 Stage 5 原样复核资格**；对 **C1 混合研究集合按分析用途分轨**：预注册有效且剩余未暴露研究足以独立验证/合并时，仅未暴露子集分析保留 `Confirmatory`，含已暴露条目的全量/敏感性分析标为 `Exploratory`，否则整体走 `Exploratory`；严禁将探索性分析伪称“事前预注册”，任何新 `Confirmatory` 主张须按新协议在**此前从未检视的独立新数据**上检验）；
  - `Deductive` 轨：专用于范式 `B`（纯理论与数学证明）；
  - `Interpretive` 轨：专用于范式 `C3`（质性研究）。
- **样本访问与暴露锁（按范式精确适用，不跨范式混套）**：
  - 范式 **A / C2**：按 [`automation-protocols.md`](automation-protocols.md) 第二节 `PIPELINE_STATE.md` Schema 中的 `§3.1` 不可变事件表 + 分时点资格快照表登记，并于协议冻结时刻写入首条 `Snapshot UTC` 行；
  - 范式 **C1**：按 [`automation-protocols.md`](automation-protocols.md) 第二节 `PIPELINE_STATE.md` Schema 中的 `§3.2` 不可变事件表 + 分时点资格快照表登记，并于协议冻结时刻写入首条 `Snapshot UTC` 行；
  - 范式 **C3**：按 [`automation-protocols.md`](automation-protocols.md) 第二节 `PIPELINE_STATE.md` Schema 中的 `§3.3` 初始化试编码暴露表与初始编码本版本（不套用实证 `Confirmatory` 访问锁）；
  - 范式 **B**：仅记录协议版本与冻结时间戳（不受实证访问锁约束）。
- **互斥路线抉择**：存在互斥方法/架构/统计设计时，按 [`automation-protocols.md`](automation-protocols.md) 第四节发起 3–128 席（至少 3 席、最多 128 席，自主判断）高推理跨厂商投票定案。

### 2. 按主范式冻结协议，按主张补充验证

按 `00_intake_spec.md` 的主范式组织流程。对每个预期主张登记 ID、证据类型、适用协议轨、独立复核方法与通过标准。混合型论文按证据选用下表相应要求，实证部分单独适用访问锁。未涉及的范式不整套引入。

| 范式 / 子类型 | 必须冻结的协议核心项 |
| :--- | :--- |
| **范式 A · 实证实验（AI / CS / 工程）** | Problem Formulation 与假设边界；公平基线清单（同数据、同评测脚本、合理调参预算）；物理隔离数据划分（**探针开发折** vs **最终独立测试集**）；涉及交叉验证时严格 `foldwise` 折内预处理规则（禁全队列标准化/插补或跨时间泄漏）；主/次指标、消融矩阵、固定随机种子列表、统计显著性检验与多重比较校正口径；Stage 4 量化 Pilot 通过阈值 |
| **范式 B · 纯理论与数学证明（`Deductive`）** | 公理、记号与前置假设清单；主定理 → 关键引理依赖有向图（DAG）；关键引理独立校验标准；Stage 4 针对性反例与退化参数边界检查清单；Stage 5 完整证明独立复核方式（独立只读重证 / SymPy 符号检验 / Lean 或形式化 `proof-checker`） |
| **范式 C1 · 系统综述 / Meta 分析** | 目标数据库与可复现精确检索式；PRISMA 纳排标准与标准化数据抽取表；小样本双代理试筛一致率阈值（Cohen's $\kappa$）与种子文献召回率门槛；**若含 Meta 分析，须同步冻结**：效应量定义、效应方向约定、合并统计模型（固定/随机效应及估计器）、置信区间方法、异质性指标（$I^2$/$\tau^2$/$Q$）及未暴露 `Confirmatory` 与全量/敏感性 `Exploratory` 分开报告规则 |
| **范式 C2 · 医学 / 社科固定队列统计推断** | 已核验伦理批件与受限数据授权引用；样本量与统计功效/精度依据；变量操作化定义表（暴露/结局/协变量/工具变量）；主统计模型与目标估计量（Estimand）；Stage 4 合成模拟或结局盲态干跑口径；稳健性、异质性与缺失值处理方案 |
| **范式 C3 · 质性研究（`Interpretive`）** | 理论分析框架与研究立场；抽样策略（目的抽样/理论抽样）与饱和度判据；初始编码本（编码定义、纳入/排除边界与反例规则）；小样本双审试编码一致率阈值（$\kappa$）与试编码暴露样本处理口径；多源证据三角互证与成员校验/审计追踪规则 |

**算法和多模块方案（含双门取舍、覆盖/回滚与缺陷修复硬豁免）**。对每个声称有贡献的模块，预定完整方案与移除、简化或替换该模块的最小对照，记录其余保持不变的条件。冻结数据划分、调参次数、计算或时间预算、停止规则、随机种子、独立统计单位、重复与聚合方式、预期增益、**非劣效边界 $\delta$**（用于剪枝简化门）、**最小有意义增益 $\Delta$**（用于新增复杂度/方法迭代门）及成本上限，并登记比较族与多重比较校正口径。区分原方法复现、适配实现和外部报告值，登记改动及可比范围。同时冻结以下四条硬规则（双门规则仅限范式 A 算法/多模块方案，混合论文按主张适用；范式边界见 [`domain-and-format-adapters.md`](domain-and-format-adapters.md) 第一节）：
- **合格在位者定义**：仅指经独立 `verify`/`clean-replay` 通过、无硬缺陷且同划分/同脚本/同预算可比的当前采用版本；凡含数据泄漏、Bug、不公平基线、统计假设违背或协议偏离的旧结果一律作废，**不得充当合格在位者或回滚基准**。
- **剪枝简化门（主场在 Stage 4 隔离开发折）**：移除或简化模块后，若性能达到预冻结非劣效边界 $\delta$ 或更优且复杂度/成本更低，采纳更简版（不设“必须严格更高分”门槛；未预冻结 $\delta$ 时平局/区间跨界不得宣称等价，仅记“未证实有增益”并默认倾向更简版）。
- **新增复杂度 / 方法迭代门**：新增模块或非缺陷修复类方法调整，须在同预算可比下由独立 `verify` 确认同时满足「达到冻结 $\Delta$ + 校正后统计显著」方可取代合格在位者，否则恢复采用合格在位者；**严禁按单次点估计或噪声抖动择优，亦严禁删除或覆写失败尝试与回滚记录**。
- **缺陷修复硬豁免（全范式适用）**：修复数据泄漏、Bug、不公平基线、统计假设违背、协议偏离或污染证据的版本，**无论指标升降一律无条件取代并作废旧结果**，严禁以“未严格更优”为由回滚。

**方法↔执行绑定与探针三档预冻结**。在 Stage 3 同步登记两项前置契约：① 在逐项验证计划中写明关键方法条款（公式项/系数、激活/损失、超参默认值、折内预处理/划分、统计模型/协变量/缺失处理、随机种子、停止条件、检索/纳排规则或编码本版本）对应的预期代码/脚本/配置/证明路径与断言方式（无可执行代码时标 `N/A` 理由），供 Stage 5 与 Stage 7 核验；② 预先冻结 Stage 4 `Good / Engineer / Bad` 客观判定边界及允许的工程修调空间，禁止看到探针结果后事后放宽口径。


### 3. `03_method_and_protocol.md` 中 `Protocol Amendment Log` 标准化模板

```markdown
## Protocol Amendment Log（追加记录，保留原版与失败证据）
| Protocol Version | Freeze UTC | Protocol Track | Trigger Stage | Touches Core Hypothesis | Touches Split/Sample/Method/S4 Criteria | Stage 4 Invalidated | Related Exposed Entries / Amendment Basis | Exact Diff Summary |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `v1` | `<UTC>` | `<Track>` | `Stage 3` | `false` | `false` | `false` | 初始冻结协议 | `-` |
| `v2` | `<UTC>` | `<Track>` | `<Stage X>` | `true/false` | `true/false` | `true/false` | `<关联暴露条目或原失败证据索引>` | `<精确变更条目>` |
```

> 级联失效规则严格遵循 [`automation-protocols.md`](automation-protocols.md) 第三节 §3.2：凡 `Touches Core Hypothesis == true`（必先更新 Stage 2 立项书）或 `Touches Split/Sample/Method/S4 Criteria == true`，原 Stage 4 记录一律自动失效并强制重过 Stage 4。

### 4. Stage 3 出口门禁核验
- [ ] 设计方案逻辑自洽，无明显数据泄漏、时间穿越或循环论证；
- [ ] 协议与当前生效的 `02_hypothesis_charter.md` 100% 一致；
- [ ] 已按主范式、逐项计划与协议轨完整冻结 Stage 4 与 Stage 5 核验标准，并在 `PIPELINE_STATE.md` 写入协议冻结时间戳及对应范式登记项（混合论文按每类主张分别登记。A/C1/C2 写入 §3.1/§3.2 首条冻结快照；C3 初始化 §3.3；B 仅登记版本与时间戳）。

---

## Stage 4：最小探针与快速证伪（`04_pilot_killtest_report.md`）

Stage 4 是全流程的核心止损阀：**目标不是“证明自己行”，而是用最低成本主动攻击并尝试推翻当前方案**。

### 1. 分范式 × 协议轨探针执行与对抗 Kill-Test 清单

| 范式 / 子类型 | 最小探针执行要点（按协议轨严格区分） | 对抗性 Kill-Test 必查攻击项 | 放行出口门禁 |
| :--- | :--- | :--- | :--- |
| **范式 A · 实证实验** | 在独立探针/开发划分上跑通明确标注 `pilot`/`smoke` 的最小端到端闭环，产物隔离存入 `experiments/pilot/`。`Confirmatory` 轨：**严禁接触最终测试集**并确认历史零窥视；`Exploratory` 轨：确保当次探针实现与调参无代码/数据泄漏且产物隔离 | ① 预测任务按适用条件做标签置乱或噪声对照，核查异常残余信号；② 简单强基线与预定模块对照；③ 涉及数据划分时查折内泄漏与特征穿越；④ 极端规模与边界输入测试 | 无静默异常与泄漏、核心信号达 Stage 3 冻结阈值、对应协议轨隔离要求全部通过 |
| **范式 B · 纯理论证明（`Deductive`）** | 对主定理依赖的关键核心引理执行独立推导与符号/数值验证（SymPy / 形式化脚本），记录存入 `proofs/pilot/`；核查前置公理与假设集合内部无矛盾 | ① 构造 2–3 个针对性反例尝试推翻关键引理；② 极端/退化参数边界（0、无穷、奇异矩阵、边界维数等）试探；③ 隐含正则性/可微/独立性条件缺失测试 | 关键核心引理过检、前置假设自洽无矛盾、全部反例与退化边界试探通过 |
| **范式 C1 · 系统综述 / Meta** | 小样本双代理独立试筛与试抽取（记录存入 `synthesis/pilot/`），计算一致率 $\kappa$ 与已知种子文献召回率；**仅对 `PIPELINE_STATE.md` §3.2 表 A 尚无记录且在试筛期真实首次查看结局/效应的研究追加不可变首次访问事件（严禁对 `pre_freeze` 已建行研究重复登记），并在表 B 按每个 `Study ID` 分别追加试筛结束时点快照**（已暴露条目与访问日志缺失的 `UNKNOWN` 条目均设为 `Confirmatory Eligible = false`，无论是否调整纳排标准；日志可核验未暴露条目按表 B 快照规则保留独立验证资格）。`Confirmatory` 轨确认剩余未暴露研究集合未被检视且足以支撑验证；`Exploratory` 轨确保当次试筛与提取脚本无技术漏洞且暴露清单透明 | ① 已知种子文献漏召压力测试；② 效应量符号/方向与单位换算映射核查；③ 边缘争议文献的纳排标准歧义测试 | $\kappa$ 与种子召回达标、逐研究暴露清单与试筛结束快照已入账并从独立 `Confirmatory` 集合隔离、对应协议轨要求通过 |
| **范式 C2 · 固定队列推断** | 在合成模拟数据或结局盲态数据上干跑完整清洗与统计管线（记录存入 `synthesis/pilot/`）。`Confirmatory` 轨：**严禁窥视真实队列结局**并确认历史零窥视；`Exploratory` 轨：仅核验当次干跑实现无代码/预处理泄漏与数值稳定性（不要求历史零窥视，避免返修死锁） | ① 模拟已知混杂偏倚与伪关联测试；② 缺失值机制敏感性与收敛稳定性测试；③ 极端协变量/共线性边界测试 | 模拟/盲态干跑达 Stage 3 标准、对应协议轨盲态/无泄漏要求通过 |
| **范式 C3 · 质性研究（`Interpretive`）** | 小样本双审独立试编码（记录存入 `synthesis/pilot/`），计算编码一致率 $\kappa$ 并在 `PIPELINE_STATE.md` §3.3 登记**试编码暴露样本清单**；若修订编码本须同步在 `03_method_and_protocol.md`（`Interpretive` 轨 `Protocol Amendment Log`）与 §3.3 记录迭代轨迹并明确暴露样本处理口径 | ① 高歧义片段编码边界测试；② 主动搜寻与初始框架冲突的反例案例；③ 概念密度与理论饱和度压力测试 | 双审试编码 $\kappa$ 达标、暴露样本与编码本迭代轨迹已登记、反例与饱和度试探通过 |

**模块取舍（剪枝简化门）**。仅用隔离的开发数据（`experiments/pilot/`，严禁触碰最终测试集），在相同预算下逐项比较完整方案与最简变体，报告效应、波动和代价。简化版在预冻结 $\delta$ 下达非劣效/持平或更优、或模块收益未达冻结 $\Delta$ 判据时（区间跨界/不确定时默认倾向简化，不设“必须严格更高分”门槛），优先经 `S4→S3→S4` 剪枝简化并记录反证；每次修订协议重过 Stage 4 计入 `S4→S3→S4` 回环上限。禁止为过关擅自更换指标、事后放宽门槛或把探针当正式证据。

### 1.5 探针三档分流（`Good / Engineer / Bad`）与防越界硬围栏

探针跑通后按 Stage 3 预冻结口径客观归入三档（`pilot_triage`），**终态仍须收敛至既有 4 项权威 `verdict` 之一**（实测事实由独立核验认定，禁投票改写）：
- **`Good`**：全套 Kill-Test 通过、达到 Stage 3 冻结阈值且完成暴露快照登记 → 终态 `PASS_TO_STAGE_5`。
- **`Engineer`（Stage 4 内部有界工程修调态；仅当同时满足全部 4 项硬准入条件时启用，缺任一条或归因歧义一律从严直判 `Bad`）**：
  1. **Kill-Test 零方向性否决**：置乱/噪声对照、防泄漏/防穿越、反例边界与暴露锁核查全部 `PASS`；
  2. **未触发证伪判据且存在客观局部工程缺陷**：未命中 `02_hypothesis_charter.md` 证伪判据，日志明确指向实现/数值/收敛缺陷（如代码逻辑 Bug、精度下溢/梯度失稳、求解器未达收敛容差、分页转义截断），而非“已充分收敛但仍被等预算基线/简化版击败”；
  3. **100% 落入硬白名单且零触碰硬黑名单**：
     - **硬白名单（唯一允许项）**：纯实现 Bug、数值稳定性修复（如 `fp16→fp32`/梯度裁剪/防除零容差）、Stage 3 冻结预算内且**对称作用于基线与简化对照**的收敛工程超参（如学习率、warmup、batch size、求解器容差）；
     - **硬黑名单（触及任一条即禁入 `Engineer`）**：修改 RQ/核心假设/双边判据；修改 Stage 3 冻结主指标、通过阈值、$\delta$/$\Delta$、数据划分、固定随机种子列表（禁挑种子）、统计估计量、方法核心模块、PRISMA 纳排标准或质性编码本；触碰最终测试集（A）、真实队列结局（C2）或扩抽 C1 未暴露研究；删样本/剔离群点或只给自家方法单边加预算；
  4. **三层预算有余量且与报错自愈互斥**：`PIPELINE_STATE.md` §6 的 `stage4_engineer_rounds` 满足 `current_protocol_vK < 2`、`cumulative_charter_vJ < 3`、`global_project_total < 4`（`S4→S3→S4` 回环**不重置**假设累计与全局上限；仅限跑通产出后的实现修调，与报错前 `engineering_self_healing` 严禁双向挪用）。
  - **反幸存者偏差与全量复验**：每轮产物隔离落盘至只追加子目录 `v<K>_r0/`、`v<K>_r1/`、`v<K>_r2/`（**严禁删除或覆盖前轮失败产物**）；每轮修调后必须**全套重跑** Kill-Test、等预算基线/简版对照与暴露锁核查并追加写入下方 §2.5 审计表；预算耗尽仍未达标强制转 `Bad`。
  - **五范式边界**：**A** 主适用；**B** 仅限 `proofs/pilot/` 校验脚本自身 Bug（任何引理反例、公理矛盾或增补前提直判 `Bad`）；**C1** 仅限检索/解析/换算脚本 Bug 且零扩抽未暴露研究；**C2** 仅限合成或结局盲态干跑（禁触真实队列结局）；**C3** `N/A`（不启用，编码本修订沿用既有 Stage 3 `Protocol Amendment Log` 与 §3.3 登记）。
- **`Bad`**：触发 Kill-Test 否决或证伪判据、不满足 `Engineer` 准入条件、归因歧义，或 `Engineer` 预算耗尽仍未达标 → 按下方第 3 节刚性止损纪律保留失败证据并经 3–128 席投票走 `FAIL_BACKTRACK_S2` / `FAIL_BACKTRACK_S3`（科学回环亦耗尽则 `BLOCKED_ESCALATE`）。


> **Stage 4 结束强制登记动作（全路径通用，不限于 PASS）**：无论本阶段最终裁决为放行进入 Stage 5、判定 `FAIL` 回环还是触发阻塞上报，均须在落盘 `04_pilot_killtest_report.md` 之前完成对应登记——范式 A / C1 / C2 须核查并补记 `PIPELINE_STATE.md` §3.1 表 A 或 §3.2 表 A 中探针/试筛期发生的任何**真实首次访问事件**（仅表 A 尚无记录者，严禁对 `pre_freeze` 已有记录重复建行；含意外触碰最终测试集或真实队列结局的 `pilot(vK)` 泄漏事件），并在表 B **按每个 `Resource ID` / `Study ID` 分别追加一条探针/试筛结束时点（`Snapshot UTC`）的同版本资格快照**（受暴露条目与访问日志不足的 `UNKNOWN` 条目均明确记为 `Confirmatory Eligible = false`，且若后续升版至 `v2`，所有已在 `v1` 表 A 登记的暴露资源/研究自动对 `v2` 保持 `Confirmatory Eligible = false`）；范式 C3 确认 §3.3 试编码暴露清单与编码本版本已落盘；范式 B 仅确认 `proofs/pilot/` 校验记录已入账。

### 2. `04_pilot_killtest_report.md` 标准化模板与失败回环裁决

```markdown
# 04_pilot_killtest_report

## 1. 探针绑定上下文
- charter_version: `vJ`
- protocol_version: `vK`
- active_protocol_track: Confirmatory | Exploratory | Deductive | Interpretive
- pilot_artifacts_dir: `experiments/pilot/` | `proofs/pilot/` | `synthesis/pilot/`
- exposure_snapshot_appended_utc: `<UTC（A/C1/C2 对应 §3.1/§3.2 结束快照；C3 对应 §3.3 暴露登记）| N/A（范式 B）>`

## 2. 冻结阈值对照与对抗 Kill-Test 结果
| 检查项 | Stage 3 冻结标准 | 探针实测结果 | 证据路径 | 状态 (`PASS` / `FAIL`) |
| :--- | :--- | :--- | :--- | :--- |
| `<核心信号 / 引理 / κ / 干跑>` | `<frozen threshold>` | `<observed>` | `<path>` | `PASS / FAIL` |
| `<Kill-Test 攻击项 1>` | `<预期防线>` | `<实测响应>` | `<path>` | `PASS / FAIL` |

## 2.5 Stage 4 Engineer 工程修调留痕表（无则填 N/A；只追加禁覆盖）
| Round (`v<K>_r0/r1/r2`) | Artifacts Dir & SHA-256 | Diagnosed Fault & Whitelist Category | Exact Code/Config Diff Pointer | Full Kill-Test & Equal-Budget Re-check | Exposure Lock Verified | Triage After Round (`Good` / `Engineer` / `Bad`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `v1_r1` | `experiments/pilot/v1_r1/` (`<sha256>`) | `<fault + whitelist>` | `<diff>` | `PASS` | `PASS` | `Good / Engineer / Bad` |

## 3. 门禁裁决与回环路由
- pilot_triage: `Good` | `Engineer` | `Bad` | `N/A`   # 终态须收敛为 Good 或 Bad（或 C3 等不适用项的 N/A）
- verdict: `PASS_TO_STAGE_5` | `FAIL_BACKTRACK_S2` | `FAIL_BACKTRACK_S3` | `BLOCKED_ESCALATE`  # 回环预算耗尽或触发硬边界时取 BLOCKED_ESCALATE
- vote_id_if_failed: `<V-xx 或 N/A>`
- rationale_and_preserved_failure_evidence: <详述裁决依据；若 FAIL 或经历 Engineer 须保留全部轮次失败证据链接>
```

### 3. FAIL / 部分证伪的刚性止损纪律
- **绝对禁令**：探针未达标且不符合上述 `Engineer` 硬准入条件（或 `Engineer` 预算已耗尽）时，**严禁硬推 Stage 5 全量执行、严禁事后放宽 Stage 3 冻结阈值、严禁原地微调口径悄悄重测**；
- **规范回环**：完整保留全部轮次失败证据，经 **3–128 席（至少 3 席、最多 128 席，自主判断）跨厂商子代理投票**（遵循 [`automation-protocols.md`](automation-protocols.md) 第四节）择一正式回环，并在 `PIPELINE_STATE.md` 累加对应回环计数（单条回环边上限 **2 次**，耗尽即熔断上报）：
  - 需切换备选课题或变更/收窄核心假设 → 回退 **`Stage 2 → Stage 3 → Stage 4`**（版本化追加立项书与 `Protocol Amendment` 并重过 Stage 4）；
  - 核心假设不变仅修正方法/证明路径/检索或编码设计 → 回退 **`Stage 3 → Stage 4`**（追加 `Protocol Amendment Log` 后重过 Stage 4）。
