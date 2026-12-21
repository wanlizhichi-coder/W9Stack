# 科研流水线领域范式、输出载体适配与技能降级手册（Domain & Format Adapters）

- **单一真源（SSOT）声明**：本手册隶属于 [`../../playbooks/paper-pipeline.md`](../../playbooks/paper-pipeline.md)，提供三大研究范式（含 C1 / C2 / C3 子类型）的领域陷阱与目录映射、LaTeX / Word DOCX / Markdown 全输出载体实渲染与零改动只读终检清单，以及可选外部技能的零依赖降级映射；状态机、访问锁、级联失效、投票与容错边界以 [`automation-protocols.md`](automation-protocols.md) 为准。
- **关联规范**：
  - 状态机、目录隔离与容错边界：[`automation-protocols.md`](automation-protocols.md)
  - 阶段模板与分范式复核清单：[`stages-discovery-to-pilot.md`](stages-discovery-to-pilot.md)、[`stages-evidence-to-draft.md`](stages-evidence-to-draft.md)
  - 外部与共生技能全局地图：[`../external-skills-map.md`](../external-skills-map.md)
  - 多模型路由与禁 `fable 5.2` 红线：[`../model-routing.md`](../model-routing.md)
  - 核心原则：[`../../principles/evidence-boundary.md`](../../principles/evidence-boundary.md)、[`../../principles/clean-replay-reproducibility.md`](../../principles/clean-replay-reproducibility.md)、[`../../principles/prove-it-works.md`](../../principles/prove-it-works.md)

---

## 一、五大研究范式子类型适配器矩阵（严禁跨范式混套）

由用户指定一个主范式。按证据选用下表中与该主张有关的验证要求。比如同一篇算法论文的收敛定理按 B 独立重证，性能比较按 A 复算，固定算例逐一核对。每条分别登记核验状态。证明通过不授予实验验证资格，数值拟合也不能代替证明。访问锁和资格快照见 [自动化协议](automation-protocols.md) 第二节，独立复核细则见 [下册](stages-evidence-to-draft.md) Stage 5 §2。

> **全范式通用合规前置**：无论属何种范式（如范式 A 医疗影像、C2 临床队列、C3 人物访谈等），均按 Stage 0 **分别判定两项适用性**——涉及人体/临床/受试者等须伦理审查者先核验有效伦理批件/豁免证明；涉及受限数据者先核验使用授权；仅缺失适用项时暂停受约束步骤并上报（见 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.3 #2），不适用项不得误阻。

| 范式 / 子类型 | 适用学科与论文形态 | 目录与产物映射 | 领域高频陷阱与刚性防线 | 独立复核重点（细则见 Stage 5 §2） | Stage 6 合法性质标签 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **范式 A · 预测 / 实验型理工实证** | AI / ML、计算机系统、计算物理/生物、工程基准与消融 | Stage 4：`experiments/pilot/`；Stage 5：`experiments/full/{measured, baseline_repro, external_published, simulation_calibration}/` | 严防全队列标准化/插补/特征选择泄漏（交叉验证时强制 `foldwise`）、时间穿越、不公平基线调参、把 `pilot`/`smoke` 或模拟结果冒充正式实测；锁定随机种子与软硬件版本 | 独立 `scripts/verify.*` 重算全部主次指标与显著性检验，空输出目录跑通 `clean-replay` 并出 SHA-256 | `Confirmatory`（预注册且最终测试集可证未提前访问）或 `Exploratory` |
| **范式 B · 纯理论与数学证明** | 纯数学、理论计算机、控制/优化/统计理论定理证明 | Stage 4：`proofs/pilot/`；Stage 5：`proofs/full/` | 严防隐含未证正则性/可微/有界/独立性假设、循环论证、边界维度或退化参数（`0`、`∞`、奇异矩阵）失效、符号跨章漂移；**不受实证预注册或测试集访问锁约束** | 独立只读重证（或 `proof-checker` / Lean / SymPy）逐行确认零跳步 + 干净环境重跑边界特例并出 SHA-256 | `Deductive / Verified` |
| **范式 C1 · 系统综述 / Meta 分析** | 循证医学、心理/教育/社科系统评价、PRISMA 综述与 Meta 合并 | Stage 4：`synthesis/pilot/`；Stage 5：`synthesis/full/` | 严防检索式不可复现、漏召种子文献、效应量方向/单位错位、将冻结前或试筛期已查看结局/效应的研究混入独立验证集合；严格按 `PIPELINE_STATE.md` §3.2 逐研究快照判定（缺日志记 `UNKNOWN / false`） | 干净环境重跑检索式、PRISMA 计数与双审抽检；含 Meta 时独立 `verify` 重算合并效应量/CI/$I^2$/$\tau^2$/$Q$，并按 Stage 5 §2 分流未暴露 `Confirmatory` 与含暴露 `Exploratory` | `Confirmatory`（有效预注册下充足未暴露研究）或 `Exploratory` |
| **范式 C2 · 医学 / 社科固定队列统计推断** | 临床观察性队列、流行病学、实证经济学、政治/社会学面板与因果推断 | Stage 4：`synthesis/pilot/`；Stage 5：`synthesis/full/` | 严防无伦理批件/数据授权强行读取、Stage 4 `Confirmatory` 轨窥视真实队列结局、隐藏事后删样或未披露多重比较 | 干净环境重跑数据清洗、主估计量（Estimand）、稳健性、异质性与缺失值敏感性脚本，核对与冻结协议 100% 一致并出 SHA-256 | `Confirmatory`（预注册且真实队列结局可证未提前访问）或 `Exploratory` |
| **范式 C3 · 质性研究** | 访谈、田野民族志、扎根理论、案例研究、话语与内容分析 | Stage 4：`synthesis/pilot/`；Stage 5：`synthesis/full/` | 严防单人主观编码无校验、修改编码本无版本轨迹、挑选性引述回避反例；**不套用 C2 队列盲态或 `Confirmatory`/`Exploratory` 二分**，试编码暴露与迭代记入 `PIPELINE_STATE.md` §3.3 | 独立复核全量双审编码一致率（$\kappa$）、仲裁日志、编码本迭代轨迹与原始证据来源三角映射账本并出 SHA-256 | `Interpretive` |

### 1.1 方法执行一致性、双门取舍与 Stage 4 `Engineer` 修调的范式边界（混合论文按主张适用）

| 范式 / 子类型 | 方法↔执行一致性审计（Stage 5 / 7 E 节） | 消融剪枝与覆盖/回滚双门 | Stage 4 `Engineer` 白名单有界修调 |
| :--- | :--- | :--- | :--- |
| **范式 A · 实证实验** | **全适用**：核对公式、损失、超参、折内预处理/划分、种子与停止条件 ↔ 冻结代码与配置 | **全适用**：剪枝简化门（$\delta$ 非劣效优先简版）+ 新增/迭代门（$\Delta$ + 校正显著）+ 缺陷修复无条件取代 | **主适用**：代码 Bug、数值稳定性、Stage 3 冻结预算内且对称于基线/简版的收敛超参 |
| **范式 B · 纯理论证明** | **变形适用**：核对命题前提、引理与步骤 ↔ `proofs/full/` 证明链及形式化/符号脚本（无可执行代码时代码侧标 `N/A`） | **仅继承缺陷修复豁免**：无消融剪枝或分数择优语义，证明缺陷修复无条件取代 | **极窄**：仅 `proofs/pilot/` 校验脚本自身语法/超时/浮点 Bug；引理反例、公理矛盾或增补假设直判 `Bad` |
| **范式 C1 · 系统综述 / Meta** | **变形适用**：核对检索式、PRISMA 纳排与 Meta 合并模型 ↔ 实际检索/抽取/合并脚本与日志 | **仅继承缺陷修复豁免**：协议/模型变更按逐研究暴露锁与 `Exploratory`/独立新数据分界处理 | **受限**：仅检索 API 分页/解析/换算脚本 Bug，**严禁扩抽未暴露研究重测 $\kappa$ 或改纳排标准** |
| **范式 C2 · 固定队列推断** | **全适用**：核对清洗规则、Estimand、协变量、主模型与缺失处理 ↔ 冻结统计脚本与参数 | **仅继承缺陷修复豁免**：禁在真实队列结局上循环剪枝择优；见结局后改设定一律 `Exploratory` | **受限**：仅合成/结局盲态干跑中的清洗或求解器收敛问题，**严禁在真实队列结局上执行** |
| **范式 C3 · 质性研究** | **变形适用**：核对抽样、编码本定义与三角互证规则 ↔ `synthesis/full/` 编码本轨迹与来源映射（无可执行脚本时代码侧标 `N/A`） | **仅继承缺陷修复豁免**：编码本迭代沿用 `Interpretive` 与 §3.3 登记，不套用分数回滚或 `Exploratory` 降级 | **不适用（`N/A`）**：纯脚本报错归 `engineering_self_healing`，编码修订走既有 Stage 3 `Protocol Amendment Log` |

---

## 二、全输出载体适配器（LaTeX / Word DOCX / Markdown）

所有载体均严格遵循 [`stages-evidence-to-draft.md`](stages-evidence-to-draft.md) Stage 8 的 5 步不可颠倒顺序与异常回流规则（波及结论/口径退 `6→7→8`；波及正文/数字/引文退 `7→8`；纯元数据或零内容版式微调完整重跑 Stage 8 步骤 5，终检确认零硬伤且不再改动文件后冻结 `submission_binding`）：

| 维度 | Word DOCX（**默认载体，默认使用 Microsoft Word 软件**；`08_first_draft.docx`） | LaTeX（`08_first_draft.pdf`） | Markdown（`08_first_draft.md`） |
| :--- | :--- | :--- | :--- |
| **模板与结构规范** | 语义样式层级（Heading 1–3 / Body / Caption），禁手工零散调格式；默认用**原生 OMML 公式**，指定 MathType 时按下文验收；学术三线表；**Zotero 引文域**；默认使用 **Microsoft Word 软件** | 目标出口官方类文件与模板（顶会/SCI/IEEE/ACM/Springer/学位论文）；固定 UTF-8 `refs.bib` 样式 | 规范 Pandoc/CommonMark；标准 `$`/`$$` 数学公式；相对路径嵌入 `figures/...`；引用键与 `refs.bib` 一一对应 |
| **编译 / 渲染基线（Stage 8 步骤 1 & 5）** | 默认调用本机 **Microsoft Word 软件** 核查刷新公式、三线表与 Zotero 引文域（零 `Error! Reference source not found.`），直接由 **Microsoft Word 软件** 导出 PDF/渲染图目视检查（不默认用 LibreOffice 近似替代；未安装则上报确认） | 跑通完整多轮编译链（`xelatex`/`pdflatex`/`lualatex` + `bibtex`/`biber` + 交叉引用收敛），确认**零报错、零 `??` 断链**与零严重 Overfull `\hbox` | 宿主预览或 Pandoc 渲染预览，核查公式、表格对齐、本地图片可加载且**全部相对链接零断链** |
| **终版目视与篇幅硬上限（Stage 8 步骤 5）** | 逐页目视 **Microsoft Word 软件** 导出的最终渲染图：零跨页表格截断、公式错位或页眉页脚错乱；按 `00_intake_spec.md` `page_word_limit` 实测全部适用单位及计入/排除范围 | 逐页渲染最终 PDF 图像（如 `pdftoppm`）目视核查：零版面溢出、图表裁切、异常断页/孤行；按 `page_word_limit` 实测全部适用单位及计入/排除范围 | 通篇核查最终渲染预览无破损；按 `page_word_limit` 实测全部适用单位（字数与/或导出页数）及计入/排除范围 |
| **零改动只读元数据与匿名终检（Stage 8 步骤 5）** | 只读核查 OOXML `docProps/core.xml`、`docProps/app.xml`、残留批注（`word/comments.xml`）及未接受修订（`w:ins`/`w:del`）：全出口须清零批注与未接受修订，`double_blind` 零身份泄漏，非双盲核验署名准确 | 只读检查最终 PDF 元数据（`pdfinfo`：`Author`/`Creator`/`Producer`/`Title`/书签/路径）：`double_blind` 零身份与本地路径泄漏，非双盲核验署名准确 | 只读扫描 YAML Frontmatter、HTML 注释与本地绝对路径（如 `/Users/<username>/`）：全出口零本地路径泄漏，`double_blind` 零身份泄漏，非双盲核验署名准确 |

### S4 载体一致性与可编辑性

- **Stage 0 试制**。按交付清单确定唯一内容基准与衍生方向。用包含典型与复杂公式、表、图和引文的适用样件，在指定软件与版本中实测生成、编辑、保存、关闭、重开和导出。将无法完成的环节及原因写入验收记录。
- **Stage 7 逐项对照**。按章节、主张、公式、图表及引文 ID 将各载体和补充材料映射到主源。核对文字与限定条件、公式结构、撇号和上下标、表格数值与单位、图像与题注、引文归属和跳转目标。允许约定的分页、换行或编号差异，记录其映射。抽取失败或疑似数学不等价时逐处对照源文件与实际渲染，数量或哈希相同不能单独证明语义一致。
- **Stage 7–8 对象实测**。逐件盘点 OMML、MathType 嵌入对象、图片与纯文本。要求 MathType 时，在目标软件中打开代表性对象的副本，修改内部符号并保存、关闭、重开，验证修改保留且仍能编辑。图片预览、文件后缀或仅检测到嵌入标志均不足以通过。按约定覆盖每类与异常对象，记录实测范围与渲染证据，禁止修改已冻结原件。
- **Stage 8 绑定**。记录受审文件清单和逐件 SHA-256。重建或更改任何文件后，按 [下册](stages-evidence-to-draft.md) Stage 8 核对差异和复审范围，再对实际交付版本重复适用检查。

---

## 三、可选共生外部技能按阶段联动与零依赖降级映射

本流水线对所有外部技能保持 **零强依赖**（全局地图见 [`../external-skills-map.md`](../external-skills-map.md)）。已安装则按需调用，未安装直接走右侧内建降级方案（联动 `/w9-swarm`、`/w9-multi-agent-review` 与投票时统一遵循 [`../model-routing.md`](../model-routing.md) 禁 `fable 5.2` 红线及 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1 容错授权边界）：

| 流水线阶段 | 可选外部技能（按需联动） | 未安装时的内建零依赖降级方案 |
| :--- | :--- | :--- |
| **Stage 1–2（侦察与立项）** | `research-lit`、`paper-lookup`、`supervisor-deep-research`、`nature-academic-search`、`idea-evaluator`、`novelty-check`、`scientific-brainstorming` | 联动 `/w9-swarm` 并发合规只读子代理检索公开学术 API/文献源，核验 DOI/arXiv 元数据写入 `refs.bib`；Stage 2 按 `automation-protocols.md` §4.5 #4 依合格候选数确定性定案 |
| **Stage 3–4（设计与探针）** | `experimental-design`、`hypothesis-generation`、`experiment-plan`、`formula-derivation`、`proof-writer`、`proof-checker` | 按本手册第一节与 `stages-discovery-to-pilot.md` Stage 3–4 冻结分范式协议、在隔离 `pilot/` 跑通探针并执行 Kill-Test（范式 B 用 Python/SymPy 或独立只读子代理逐行校验引理与反例） |
| **Stage 5（全量证据与复核）** | `ablation-planner`、`statistical-analysis`、`experiment-audit`、`analyze-results`、`sympy`、`lean-formalize` | 联动 `/w9-swarm` 写隔离执行全量切片，按 `stages-evidence-to-draft.md` Stage 5 §2 产出对应范式独立 `verify` / 等价 `clean-replay` 记录与 SHA-256 清单 |
| **Stage 6–7（蓝图、图表与成文）** | **自动扫描本机 `~/.agents/skills/` 匹配目标期刊/领域叙事与写作 skill**（如 `nature-writing`、`ml-paper-writing`、`systems-paper-writing`、`scientific-writing` 等），经 `/w9-swarm` 多 skill 协同定蓝图；图表与审计联动 `result-to-claim`、`scientific-visualization`、`academic-plotting`、`nature-figure`、`draw-*`、`design-scientific-figure`、`audit-scientific-figure`、`nature-ref-verifier`、`citation-audit` | 零匹配叙事 skill 时自动抽样目标期刊近 1–2 年 3–5 篇范文提炼规范；脚本化用 `matplotlib`/`seaborn`/`graphviz`/TikZ/SVG 生成色盲安全矢量图并逐张目视审查；逆向分章起草后主线程统稿（默认 Word `.docx`）+ 数字与引文双审计 |
| **Stage 8 & 返修（审校与封包）** | `venue-templates`、`paper-compile`、`nature-paper2word`、`unify-thesis-docx-styles`、`manage-zotero-docx-citations`、`academic-human-polish`、`humanizer-academic-zh`、`nature-polishing`、`paper-claim-audit`、`pre-submission-reviewer`、`nature-reviewer`、`kill-argument`、`rebuttal-guidance`、`p-accept`（可选外部同行对标工具：仅作辅助参考不作门禁，跨学科未校准出口禁套默认 25% 录用率，严控未公开稿件远程外发且禁 `fable 5.2`） | 原生工具链完成 Microsoft Word / LaTeX / Pandoc 编译渲染与目视检查；按四维许愿透镜保真精修；联动 `/w9-multi-agent-review` 执行 3–128 席跨厂商模拟审稿；盲审独立提交后按 `stages-evidence-to-draft.md` Stage 8 步骤 3 执行内置「目标期刊同行对标与竞争力评估」（匿名混排、六维独立排名、A/B 双向换位对决与五问诊断，缺池即跳过且不计入盲审投票）；用 OOXML/`pdfinfo`/正则只读脚本完成匿名元数据终检 |
