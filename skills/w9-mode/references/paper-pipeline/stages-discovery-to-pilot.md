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
- paradigm_and_subtype: A | B | C1 | C2 | C3 (source: user)                       # 必须由用户指定；未提供时暂停询问，严禁投票代选
- output_format: docx | latex | markdown (default: docx; source: default | user)  # 默认 docx，仅用户明确指定时改为 latex/markdown
- docx_app: microsoft_word (default: microsoft_word)                              # Word 载体默认使用本机 Microsoft Word 软件渲染与导出
- language: zh | en (source: user | venue_default)

## 3. 客观合规硬约束（严禁投票猜测；必须凭真实文件或出口官方规范查证）
- anonymity_mode: double_blind | single_blind | open_review | thesis_named
  - verification_source: <目标出口官方投稿指南 URL / 规范文件>
- page_word_limit: <精确页数或字数硬上限，写明是否含参考文献/附录>
  - verification_source: <目标出口官方规范来源>
- restricted_data_authorization: VERIFIED(<授权文件路径>) | NOT_APPLICABLE | MISSING_BLOCKED
- ethics_approval_or_exemption: VERIFIED(<批件/豁免文件路径及编号>) | NOT_APPLICABLE | MISSING_BLOCKED
  > 硬阻塞规则：凡涉及须伦理审查（人体/临床/受试者等）或须授权访问的受限数据/研究，若缺失可核验的有效伦理批件/豁免证明或受限数据使用授权文件，必须立即暂停受其约束的步骤并按 automation-protocols.md 第五节 §5.3 #2 上报，严禁投票替代核验。

## 4. 切入路径与版本路由结论（按 automation-protocols.md 第三节 §3.1 判定）
- entry_mode: path1_fresh_or_resume | path2_external_results | path2_external_draft | path2_external_revision | verified_native_revision
- verified_hash_summary: <既有材料与 PIPELINE_STATE.md / 账本哈希核对结果>
- next_stage_to_execute: <Stage 1 / Stage X / Revision Loop / PAUSED_BLOCKED（仅暂停受缺失伦理批件或数据授权约束的步骤或整链）>
- fault_tolerance_authorized: false   # 默认 false；仅用户显式授权时为 true
```

### 3. Stage 0 出口门禁核验
- [ ] 环境工具链可达且已有资产盘点完成（无访问限制文件均已入账 SHA-256；受伦理批件或数据授权约束且尚未完成核验的待授权资产先以 `PENDING_CLEARANCE_DO_NOT_READ` 完成盘点、不得阻断无关前置步骤，待授权核验后再读取并补算哈希）；
- [ ] 目标出口与研究范式已由用户明确指定（未提供则已询问确认，未投票代选），载体已锁定（默认 Word DOCX + Microsoft Word 软件可用），客观合规硬约束全部凭真实文件或官方规范核实（受伦理批件或数据授权约束的步骤须有效文件齐备方可放行）；
- [ ] `PIPELINE_STATE.md` 与项目目录骨架初始化完成，切入路径与下一执行阶段无歧义锁定。

---

## Stage 1：前沿侦察与缺口定位（`01_landscape_matrix.md` & `refs.bib`）

### 1. 时间倒序分层精读（≥100 篇）与零幻觉元数据核验
- **时间梯度检索顺序（硬要求）**：围绕用户在 Stage 0 给定的 `research_topic`，严格按 **「近 1 年 → 近 2 年 → 近 3 年 → ……」** 由近及远逐年递推检索与阅读（先吃透最近 1 年最新进展与刚发表的 SOTA，再向近 2 年、近 3 年及更早经典奠基文献扩展）。
- **阅读量硬下限（≥100 篇）**：去重并完成元数据核验后，**累计阅读并整理至少 100 篇真实论文**（若极窄细分主题客观存量不足 100 篇，须通过同义词扩展与直接上下游邻域补齐；若穷尽各库后仍客观不足 100 篇，须附完整检索日志上报用户确认，**严禁编造或注水凑数**）。
- **弹性并发切片**：按 **时间窗口（近 1 年 / 近 2 年 / 近 3 年 / 更早）× 数据库/子方向**（arXiv / Semantic Scholar / OpenAlex / PubMed / Crossref / 本地文献库）联动 [`../../../w9-swarm/SKILL.md`](../../../w9-swarm/SKILL.md) 派发不限个数合规只读子代理并行检索、精读与结构化提取，主线程负责全局去重、总数核对与跨时间层综合整理（模型红线与容错边界见 [`../model-routing.md`](../model-routing.md) 与 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1）。
- **逐条元数据真伪核验（零幻觉底线）**：
  - 每条收入 `refs.bib` 的文献必须核实真实作者列表、发表年份、准确标题、期刊/会议名与可解析标识（DOI / arXiv ID / PMID / ISBN，灰色文献须标明可复核的本地归档或官方公开出处）；
  - 无法核实的疑似幻觉条目一律标为 `UNVERIFIED_REJECTED` 并丢弃，严禁写入 `refs.bib` 或计入 100 篇计数。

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
```

### 3. Stage 1 出口门禁核验
- [ ] 围绕用户给定的题目/主题，按 **近 1 年 → 近 2 年 → 近 3 年 → ……** 倒序时间分层完成去重后 **≥ 100 篇**真实论文精读与系统整理（极窄领域客观存量不足时已附穷尽日志并经用户确认）；
- [ ] `refs.bib` 中每条文献元数据 100% 可核实溯源，零幻觉引文；
- [ ] 至少提炼出 1 个有直接文献证据支撑的清晰结构性 Gap。

---

## Stage 2：假设冻结与选题立项（`02_hypothesis_charter.md`）

### 1. 候选课题构造、防撞车筛查与确定性定案
1. 基于 `01_landscape_matrix.md` 构造 **2–4 个具体、可证伪的候选课题**，逐项执行防撞车核查（检索最相近工作并显式写明不可替代差异）与可行性审计（数据可达性、算力/时间预算、理论或实证可验证性），剔除撞车或不可行项；
2. 发起定案前，对全部合格候选按客观先验维度 **「可证伪性优先 → 可复现性优先 → 低复杂度优先」** 赋予不可更改的静态编号（`A < B < C ...`）；
3. 严格按主干 Playbook Stage 2 与 [`automation-protocols.md`](automation-protocols.md) §4.5 #4 的唯一确定性规则定案：
   - **0 个合格候选** → 触发 `S2 → S1` 回环（单边上限 2 次），扩大或切换问题域重新侦察；
   - **仅剩 1 个合格候选** → 免互斥投票，直接立为主课题并显式登记 `fallback_topic: 无合格备选课题`（不强行凑数）；
   - **合格候选 ≥ 2 个** → 按 [`automation-protocols.md`](automation-protocols.md) 第四节发起 **3–5 席高推理跨厂商子代理投票**，确定性定出唯一主课题与 1 个备选回退课题。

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
- [ ] RQ 与核心假设明确可证伪，与现有 SOTA 差异有真实文献背书；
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
- **互斥路线抉择**：存在互斥方法/架构/统计设计时，按 [`automation-protocols.md`](automation-protocols.md) 第四节发起 3–5 席高推理跨厂商投票定案。

### 2. 按所属范式与子类型冻结专属协议（严禁跨范式混套）

根据 `00_intake_spec.md` 锁定的唯一范式子类型，在 `03_method_and_protocol.md` 中**只启用对应区块**：

| 范式 / 子类型 | 必须冻结的协议核心项 |
| :--- | :--- |
| **范式 A · 实证实验（AI / CS / 工程）** | Problem Formulation 与假设边界；公平基线清单（同数据、同评测脚本、合理调参预算）；物理隔离数据划分（**探针开发折** vs **最终独立测试集**）；严格 `foldwise` 折内预处理规则（禁全队列标准化/插补或跨时间泄漏）；主/次指标、消融矩阵、固定随机种子列表、统计显著性检验与多重比较校正口径；Stage 4 量化 Pilot 通过阈值 |
| **范式 B · 纯理论与数学证明（`Deductive`）** | 公理、记号与前置假设清单；主定理 → 关键引理依赖有向图（DAG）；关键引理独立校验标准；Stage 4 针对性反例与退化参数边界检查清单；Stage 5 完整证明独立复核方式（独立只读重证 / SymPy 符号检验 / Lean 或形式化 `proof-checker`） |
| **范式 C1 · 系统综述 / Meta 分析** | 目标数据库与可复现精确检索式；PRISMA 纳排标准与标准化数据抽取表；小样本双代理试筛一致率阈值（Cohen's $\kappa$）与种子文献召回率门槛；**若含 Meta 分析，须同步冻结**：效应量定义、效应方向约定、合并统计模型（固定/随机效应及估计器）、置信区间方法、异质性指标（$I^2$/$\tau^2$/$Q$）及未暴露 `Confirmatory` 与全量/敏感性 `Exploratory` 分开报告规则 |
| **范式 C2 · 医学 / 社科固定队列统计推断** | 已核验伦理批件与受限数据授权引用；样本量与统计功效/精度依据；变量操作化定义表（暴露/结局/协变量/工具变量）；主统计模型与目标估计量（Estimand）；Stage 4 合成模拟或结局盲态干跑口径；稳健性、异质性与缺失值处理方案 |
| **范式 C3 · 质性研究（`Interpretive`）** | 理论分析框架与研究立场；抽样策略（目的抽样/理论抽样）与饱和度判据；初始编码本（编码定义、纳入/排除边界与反例规则）；小样本双审试编码一致率阈值（$\kappa$）与试编码暴露样本处理口径；多源证据三角互证与成员校验/审计追踪规则 |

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
- [ ] 已按所属范式子类型与协议轨完整冻结 Stage 4 与 Stage 5 核验标准，并在 `PIPELINE_STATE.md` 写入协议冻结时间戳及对应范式登记项（A/C1/C2 写入 §3.1/§3.2 首条冻结快照；C3 初始化 §3.3；B 仅登记版本与时间戳）。

---

## Stage 4：最小探针与快速证伪（`04_pilot_killtest_report.md`）

Stage 4 是全流程的核心止损阀：**目标不是“证明自己行”，而是用最低成本主动攻击并尝试推翻当前方案**。

### 1. 分范式 × 协议轨探针执行与对抗 Kill-Test 清单

| 范式 / 子类型 | 最小探针执行要点（按协议轨严格区分） | 对抗性 Kill-Test 必查攻击项 | 放行出口门禁 |
| :--- | :--- | :--- | :--- |
| **范式 A · 实证实验** | 在独立探针/开发划分上跑通明确标注 `pilot`/`smoke` 的最小端到端闭环，产物隔离存入 `experiments/pilot/`。`Confirmatory` 轨：**严禁接触最终测试集**并确认历史零窥视；`Exploratory` 轨：确保当次探针实现与调参无代码/数据泄漏且产物隔离 | ① 退化/随机置乱输入检验（打乱标签或注入纯噪声时性能必须塌缩至基线）；② 简单强基线对照；③ 折内防泄漏与特征穿越扫描；④ 极端规模/边界输入崩溃测试 | 无静默异常与泄漏、核心信号达 Stage 3 冻结阈值、对应协议轨隔离要求全部通过 |
| **范式 B · 纯理论证明（`Deductive`）** | 对主定理依赖的关键核心引理执行独立推导与符号/数值验证（SymPy / 形式化脚本），记录存入 `proofs/pilot/`；核查前置公理与假设集合内部无矛盾 | ① 构造 2–3 个针对性反例尝试推翻关键引理；② 极端/退化参数边界（0、无穷、奇异矩阵、边界维数等）试探；③ 隐含正则性/可微/独立性条件缺失测试 | 关键核心引理过检、前置假设自洽无矛盾、全部反例与退化边界试探通过 |
| **范式 C1 · 系统综述 / Meta** | 小样本双代理独立试筛与试抽取（记录存入 `synthesis/pilot/`），计算一致率 $\kappa$ 与已知种子文献召回率；**仅对 `PIPELINE_STATE.md` §3.2 表 A 尚无记录且在试筛期真实首次查看结局/效应的研究追加不可变首次访问事件（严禁对 `pre_freeze` 已建行研究重复登记），并在表 B 按每个 `Study ID` 分别追加试筛结束时点快照**（已暴露条目与访问日志缺失的 `UNKNOWN` 条目均设为 `Confirmatory Eligible = false`，无论是否调整纳排标准；日志可核验未暴露条目按表 B 快照规则保留独立验证资格）。`Confirmatory` 轨确认剩余未暴露研究集合未被检视且足以支撑验证；`Exploratory` 轨确保当次试筛与提取脚本无技术漏洞且暴露清单透明 | ① 已知种子文献漏召压力测试；② 效应量符号/方向与单位换算映射核查；③ 边缘争议文献的纳排标准歧义测试 | $\kappa$ 与种子召回达标、逐研究暴露清单与试筛结束快照已入账并从独立 `Confirmatory` 集合隔离、对应协议轨要求通过 |
| **范式 C2 · 固定队列推断** | 在合成模拟数据或结局盲态数据上干跑完整清洗与统计管线（记录存入 `synthesis/pilot/`）。`Confirmatory` 轨：**严禁窥视真实队列结局**并确认历史零窥视；`Exploratory` 轨：仅核验当次干跑实现无代码/预处理泄漏与数值稳定性（不要求历史零窥视，避免返修死锁） | ① 模拟已知混杂偏倚与伪关联测试；② 缺失值机制敏感性与收敛稳定性测试；③ 极端协变量/共线性边界测试 | 模拟/盲态干跑达 Stage 3 标准、对应协议轨盲态/无泄漏要求通过 |
| **范式 C3 · 质性研究（`Interpretive`）** | 小样本双审独立试编码（记录存入 `synthesis/pilot/`），计算编码一致率 $\kappa$ 并在 `PIPELINE_STATE.md` §3.3 登记**试编码暴露样本清单**；若修订编码本须同步在 `03_method_and_protocol.md`（`Interpretive` 轨 `Protocol Amendment Log`）与 §3.3 记录迭代轨迹并明确暴露样本处理口径 | ① 高歧义片段编码边界测试；② 主动搜寻与初始框架冲突的反例案例；③ 概念密度与理论饱和度压力测试 | 双审试编码 $\kappa$ 达标、暴露样本与编码本迭代轨迹已登记、反例与饱和度试探通过 |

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

## 3. 门禁裁决与回环路由
- verdict: `PASS_TO_STAGE_5` | `FAIL_BACKTRACK_S2` | `FAIL_BACKTRACK_S3` | `BLOCKED_ESCALATE`  # 回环预算耗尽或触发硬边界时取 BLOCKED_ESCALATE
- vote_id_if_failed: `<V-xx 或 N/A>`
- rationale_and_preserved_failure_evidence: <详述裁决依据；若 FAIL 须保留完整失败证据链接>
```

### 3. FAIL / 部分证伪的刚性止损纪律
- **绝对禁令**：探针未达标时，**严禁硬推 Stage 5 全量执行、严禁事后放宽 Stage 3 冻结阈值、严禁原地微调口径悄悄重测**；
- **规范回环**：完整保留失败证据，经 **3–5 席跨厂商子代理投票**（遵循 [`automation-protocols.md`](automation-protocols.md) 第四节）择一正式回环，并在 `PIPELINE_STATE.md` 累加对应回环计数（单条回环边上限 **2 次**，耗尽即熔断上报）：
  - 需切换备选课题或变更/收窄核心假设 → 回退 **`Stage 2 → Stage 3 → Stage 4`**（版本化追加立项书与 `Protocol Amendment` 并重过 Stage 4）；
  - 核心假设不变仅修正方法/证明路径/检索或编码设计 → 回退 **`Stage 3 → Stage 4`**（追加 `Protocol Amendment Log` 后重过 Stage 4）。
