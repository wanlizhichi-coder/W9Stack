# 科研流水线领域范式、输出载体适配与技能降级手册（Domain & Format Adapters）

- **单一真源（SSOT）声明**：本手册隶属于 [`../../playbooks/paper-pipeline.md`](../../playbooks/paper-pipeline.md)，提供三大研究范式（含 C1 / C2 / C3 子类型）的领域执行适配、LaTeX / Word DOCX / Markdown 全输出载体实渲染与零改动只读终检清单，以及可选外部技能的零依赖降级映射；任何流程拓扑、状态机、投票与容错边界冲突一律以主干 Playbook 与 [`automation-protocols.md`](automation-protocols.md) 为准。
- **关联规范**：
  - 状态机、目录隔离与容错边界：[`automation-protocols.md`](automation-protocols.md)
  - 外部与共生技能全局地图：[`../external-skills-map.md`](../external-skills-map.md)
  - 多模型路由与禁 `fable` 红线：[`../model-routing.md`](../model-routing.md)
  - 核心原则：[`../../principles/evidence-boundary.md`](../../principles/evidence-boundary.md)、[`../../principles/clean-replay-reproducibility.md`](../../principles/clean-replay-reproducibility.md)、[`../../principles/prove-it-works.md`](../../principles/prove-it-works.md)

---

## 一、五大研究范式子类型适配器矩阵（严禁跨范式混套）

依据 `00_intake_spec.md` 锁定的唯一范式子类型，**只启用对应适配行**；访问锁、分时点资格快照与级联失效规则统一委托 [`automation-protocols.md`](automation-protocols.md) 第二节 `PIPELINE_STATE.md` Schema 与第三节 §3.2 执行：

> **全范式通用合规前置**：无论属何种范式（如范式 A 医疗影像、C2 临床队列、C3 人物访谈等），均按主干 Stage 0 **分别判定两项适用性**——凡涉及人体/临床/受试者等须伦理审查者，须先凭真实文件核验有效伦理批件/豁免证明；凡涉及受限数据者，须先核验受限数据使用授权；仅当适用项缺失时暂停受其约束的步骤并上报（见 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.3 #2），不适用项不得误阻。

| 范式 / 子类型 | 适用学科与论文形态 | 目录与产物映射（对齐 `automation-protocols.md` 第一节） | 领域高频陷阱与刚性防线 | 独立 `verify` 与等价 `clean-replay` 适配 | Stage 6 合法性质标签 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **范式 A · 预测 / 实验型理工实证** | AI / ML、计算机系统、计算物理/生物、工程基准与消融研究 | Stage 4：`experiments/pilot/`；Stage 5：`experiments/full/{measured, baseline_repro, external_published, simulation_calibration}/` | 严防全队列标准化/插补/特征选择泄漏（强制 `foldwise`）、时间序列未来信息穿越、不公平基线调参、把 `pilot`/`smoke` 或模拟结果冒充真实实测；锁定随机种子与软硬件环境版本 | 独立 `scripts/verify.*` 从原始运行日志/预测文件重算全部主次指标与显著性检验（如配对 Bootstrap / Wilcoxon / McNemar / 多种子均值与区间）；在空输出目录重放评测/聚合/校验阶段并生成 SHA-256 清单 | `Confirmatory`（预注册且最终测试集可核验未提前访问）或 `Exploratory` |
| **范式 B · 纯理论与数学证明** | 纯数学、理论计算机、控制/优化/统计理论定理证明 | Stage 4：`proofs/pilot/`；Stage 5：`proofs/full/` | 严防隐含未证正则性/可微/有界/独立性假设、循环论证、边界维度或退化参数（`0`、`∞`、奇异矩阵）失效、符号定义跨章节漂移；**不受实证预注册时间戳或测试集访问锁约束** | 派发独立只读复核子代理（或形式化 `proof-checker` / Lean / 独立 SymPy 符号校验脚本），从公理与引理到主定理逐行独立重证确认零跳步；在干净环境重跑全部符号与数值边界特例并输出 SHA-256 清单 | `Deductive / Verified` |
| **范式 C1 · 系统综述 / Meta 分析** | 循证医学、心理/教育/社科系统评价、PRISMA 综述与 Meta 合并 | Stage 4：`synthesis/pilot/`；Stage 5：`synthesis/full/` | 严防检索式不可复现、漏召种子文献、效应量方向/单位换算错位、将冻结前或试筛期已查看结局/效应的研究混入独立验证集合；严格按 `PIPELINE_STATE.md` §3.2 不可变首次访问事件表 + 分时点快照表逐研究判定（日志缺失记 `UNKNOWN / false`） | 干净环境重跑完整检索式、PRISMA 计数与双代理抽取抽检；**含 Meta 时**编写独立 `scripts/verify.*` 从逐研究原始提取值重算合并效应量、置信区间与异质性统计量（$I^2$/$\tau^2$/$Q$）并跑通 `clean-replay`；无论是否含 Meta，均按**严格三步有序判定**：① 先判预注册是否有效（无效则全量仅报 `Exploratory`）；② 再判未暴露研究集合是否足以支持预定验证/合并（全部已暴露/`UNKNOWN` 或未暴露研究不足时，显式记录“无合格未暴露验证集合 / 无法估计”并仅在全量可估计时报告 `Exploratory`）；③ 仅当满足①②后，按是否存在暴露/`UNKNOWN` 条目分流——无任何暴露/`UNKNOWN` 条目时直接报告 `Confirmatory` 主结果（仅对另行探索分析标为 `Exploratory`），存在暴露/`UNKNOWN` 条目时分开报告未暴露子集 `Confirmatory` 与含暴露/`UNKNOWN` 条目的全量/敏感性 `Exploratory` | `Confirmatory`（仅限有效预注册下充足未暴露研究）或 `Exploratory` |
| **范式 C2 · 医学 / 社科固定队列统计推断** | 临床观察性队列、流行病学、实证经济学、政治/社会学面板与因果推断 | Stage 4：`synthesis/pilot/`；Stage 5：`synthesis/full/` | **硬前置（分别判定适用性）**：涉及伦理审查者须先核验有效伦理批件/豁免证明，涉及受限数据者须先核验受限数据使用授权，缺适用件即暂停受约束步骤（见 `automation-protocols.md` 第五节 §5.3 #2）；严防 Stage 4 `Confirmatory` 轨窥视真实队列结局、隐藏事后删样或未披露多重比较 | 干净环境独立重跑完整数据清洗、主估计量（Estimand）模型、稳健性检验、异质性与缺失值敏感性分析脚本；核验样本量与协变量定义和 `03_method_and_protocol.md` 100% 一致并产出 SHA-256 清单 | `Confirmatory`（预注册且真实队列结局可核验未提前访问）或 `Exploratory` |
| **范式 C3 · 质性研究** | 访谈、田野民族志、扎根理论、案例研究、话语与内容分析 | Stage 4：`synthesis/pilot/`；Stage 5：`synthesis/full/` | 严防单人主观编码无校验、修改编码本无版本轨迹、挑选性引述回避反例案例；**不套用 C2 队列结局盲态或 `Confirmatory`/`Exploratory` 二分**，试编码暴露样本与编码本迭代记录在 `PIPELINE_STATE.md` §3.3 | 独立复核全量双审编码一致率（$\kappa$）、分歧仲裁日志、编码本迭代轨迹与原始证据来源三角映射账本（每条核心主题可回溯至具体原始材料编号与反例核查记录）并产出 SHA-256 清单 | `Interpretive` |

---

## 二、全输出载体适配器（LaTeX / Word DOCX / Markdown）

所有载体均严格服从主干 Playbook Stage 8 的 5 步不可颠倒顺序：**步骤 1 基线编译/渲染 → 步骤 2–4 润色、模拟审稿与匿名/声明定稿 → 步骤 5 最终交付版完整重编译/重渲染、目视验收、篇幅上限核验与零改动只读元数据终检**。

### 2.1 三类载体核心工程规范与终检清单

| 维度 | Word DOCX（**默认载体，默认使用 Microsoft Word 软件**；`08_first_draft.docx`） | LaTeX（`08_first_draft.pdf`） | Markdown（`08_first_draft.md`） |
| :--- | :--- | :--- | :--- |
| **模板与结构规范** | 使用语义样式层级（Heading 1–3 / Body / Caption），禁止手工零散调格式；公式采用**原生 OMML**（禁低清截图）；表格用学术三线表；引文使用 **Zotero 引文域**（与主干 Stage 8 步骤 1 对齐）；编辑、域刷新与渲染默认使用 **Microsoft Word 软件** | 优先采用目标出口官方类文件与模板（顶会/SCI/IEEE/ACM/Springer/学位论文）；固定 `refs.bib` 样式与编码（UTF-8） | 规范 Pandoc/CommonMark 语法；数学公式用标准 `$` / `$$`；图表使用相对路径嵌入（如 `figures/...`）；引用键与 `refs.bib` 一一对应 |
| **编译 / 渲染基线（Stage 8 步骤 1 & 5）** | 默认调用本机 **Microsoft Word 软件** 打开核查并刷新全部公式、三线表与 Zotero 引文域（零 `Error! Reference source not found.` 域错误），直接由 **Microsoft Word 软件** 导出 PDF/页面渲染图供目视检查（不默认用 LibreOffice 等替代品近似渲染；若未安装 Microsoft Word 则上报确认） | 跑通完整多轮编译链（`xelatex`/`pdflatex`/`lualatex` + `bibtex`/`biber` + 交叉引用收敛），确认**零报错、零 `??` 断链**、零严重 Overfull `\hbox` | 通过宿主预览或 Pandoc 渲染预览，核查公式渲染、表格对齐、全部本地图片可加载且**全部相对链接零断链** |
| **终版目视与篇幅硬上限（Stage 8 步骤 5）** | 逐页目视核查由 **Microsoft Word 软件** 导出的最终 DOCX 渲染图：零表格跨页截断异常、零公式错位、零页眉页脚错乱；**严格按 `00_intake_spec.md` 锁定的 `page_word_limit` 逐项实测全部适用单位（页数上限与/或字数上限）及参考文献、图表、附录的计入/排除范围** | 将最终交付 PDF 逐页渲染为图像（如 `pdftoppm`）实际目视核查：零版面溢出、零图表裁切、零异常断页/孤行；**严格按 `00_intake_spec.md` 锁定的 `page_word_limit` 逐项实测全部适用单位（页数上限与/或字数上限）及参考文献、图表、附录的计入/排除范围** | 通篇核查最终 Markdown 渲染预览的公式、图表与表格排版无破损；**严格按 `00_intake_spec.md` 锁定的 `page_word_limit` 逐项实测全部适用单位（字数上限与/或导出页数上限）及参考文献、图表、附录的计入/排除范围** |
| **零改动只读元数据与匿名终检（Stage 8 步骤 5）** | 对刚生成的最终 DOCX 执行**只读检查**：核查 OOXML `docProps/core.xml` 与 `docProps/app.xml`（作者/修改者/单位）、残留批注（`word/comments.xml`）及未接受修订记录（`w:ins`/`w:del`）；全出口须清零残留批注与未接受修订，`double_blind` 须零身份泄漏，`single_blind`/`open_review`/`thesis_named` 核验署名与单位准确 | 对刚生成的最终 PDF 执行**只读检查**（如 `pdfinfo` / 只读元数据检查）：核验 `Author`、`Creator`、`Producer`、`Title`、书签与路径字段；`double_blind` 须零身份与本地路径泄漏，`single_blind`/`open_review`/`thesis_named` 核验署名与单位准确 | 对刚生成的最终 Markdown 执行**只读扫描**：核查 YAML Frontmatter（`author`/`affiliation`）、HTML 注释（`<!-- ... -->`）与本机绝对路径（如 `/Users/<username>/`、`/home/<username>/` 等）；全出口须零本地路径泄漏，`double_blind` 须零身份泄漏，`single_blind`/`open_review`/`thesis_named` 核验署名与单位准确 |

### 2.2 终检发现问题后的确定性回流规则（对齐主干 Stage 8 步骤 5）
- 发现问题并清理修正后，严禁跳过复检直接交付，必须按变动影响重新闭环：
  1. 清理波及正文结论、主张范围、证据口径、性质标签或已冻结符号变更 → 回流 **`Stage 6 → 7 → 8`**（更新账本与符号表、重跑双审计并走完 Stage 8 闭环）；
  2. 清理波及正文内容、数字或引文 → 回流 **`Stage 7 → 8`**（重跑双审计并走完 Stage 8 闭环）；
  3. 仅属纯元数据清理（如清零 PDF/DOCX 作者属性）或零内容变动版式微调 → **完整重跑 Stage 8 步骤 5**（重编译/重渲染 + 全载体目视验收 + 篇幅核验 + 最终封包文件零改动只读终检）；
- 终检确认全部零硬伤且**此后不再对交付文件做任何修改**后，计算最终交付文件 SHA-256 并冻结 `PIPELINE_STATE.md` 中的 `submission_binding`。

---

## 三、可选共生外部技能按阶段联动与零依赖降级映射

本流水线对所有外部技能保持 **零强依赖**（全局地图见 [`../external-skills-map.md`](../external-skills-map.md)）。若当前运行环境已安装对应技能则按需调用；未安装时直接走右侧内建降级方案，绝不阻塞主流程（注：降级路径中联动的 `/w9-swarm`、`/w9-multi-agent-review` 与方案投票均严禁 `fable` 系列模型，且其模型失败替换授权统一受 [`automation-protocols.md`](automation-protocols.md) 第五节 §5.1 约束，不自动继承换模授权）：

| 流水线阶段 | 可选外部技能（按需联动） | 未安装时的内建零依赖降级方案 |
| :--- | :--- | :--- |
| **Stage 1–2（侦察与立项）** | `research-lit`、`paper-lookup`、`supervisor-deep-research`、`nature-academic-search`、`idea-evaluator`、`novelty-check`、`scientific-brainstorming` | 联动 `/w9-swarm` 并发非 `fable` 只读子代理检索公开学术 API/文献源，人工或脚本核验 DOI/arXiv 元数据写入 `refs.bib`；Stage 2 按 `automation-protocols.md` 第四节 §4.5 #4 依合格候选数确定性定案（0 项回退 Stage 1；仅 1 项免投票直接确定并登记无备选；≥2 项发起 3–5 席跨厂商投票） |
| **Stage 3–4（设计与探针）** | `experimental-design`、`hypothesis-generation`、`experiment-plan`、`formula-derivation`、`proof-writer`、`proof-checker` | 直接按本手册第一节与主干 Stage 3–4 冻结分范式协议、在隔离 `pilot/` 目录跑通最小探针并执行对抗性 Kill-Test（范式 B 用 Python/SymPy 脚本或独立只读子代理逐行校验引理与反例） |
| **Stage 5（全量证据生产与复核）** | `ablation-planner`、`statistical-analysis`、`experiment-audit`、`analyze-results`、`sympy`、`lean-formalize` | 联动 `/w9-swarm` 写隔离执行全量切片，并按所属范式产出对应独立复核记录与 SHA-256 清单：实证/统计/Meta（A / C1 Meta / C2）编写独立 `scripts/verify.*` 在干净空目录跑通 `clean-replay`；纯理论（B）执行独立全证明链无跳步重证（可辅以 SymPy/形式化校验）与边界特例重跑；系统综述非 Meta（C1）重跑检索式/PRISMA 计数与双审抽检；质性研究（C3）独立复核全量双审编码一致率（$\kappa$）与原始证据来源三角映射账本 |
| **Stage 6–7（蓝图、图表与成文）** | **自动扫描本机 `~/.agents/skills/` 动态匹配目标期刊/领域叙事与写作 skill**（如 `nature-writing`、`nature-rockmech`、`nature-social-science`、`bestpaper-writing`、`ml-paper-writing`、`systems-paper-writing`、`scientific-writing`、`intro-drafter` 等），并联动 `/w9-swarm` 派不同只读子代理各自运用不同 skill 共同确定叙事蓝图与写作规范；图表与审计联动 `result-to-claim`、`scientific-visualization`、`academic-plotting`、`nature-figure`、`draw-*`、`design-scientific-figure`、`audit-scientific-figure`、`nature-ref-verifier`、`citation-audit` | 若本机零匹配到目标期刊/领域叙事 skill，自动降级为抽样该目标期刊近 1–2 年 3–5 篇已发表范文提炼叙事规范；直接从 Stage 5 正式产物用 `matplotlib`/`seaborn`/`graphviz`/TikZ/SVG 生成色盲安全矢量图并逐张目视审查；按逆向顺序分章起草后由主线程统稿（默认 Word `.docx`）；执行脚本化数值回溯 + 逐条引文元数据与语境双审计 |
| **Stage 8 & 返修（审校与封包）** | `venue-templates`、`paper-compile`、`nature-paper2word`、`unify-thesis-docx-styles`、`manage-zotero-docx-citations`、`academic-human-polish`、`humanizer-academic-zh`、`nature-polishing`、`paper-claim-audit`、`pre-submission-reviewer`、`nature-reviewer`、`kill-argument`、`rebuttal-guidance` | 原生工具链完成 LaTeX/Pandoc/DOCX 编译与 `pdftoppm`/预览目视检查；按四维许愿透镜精修去 AI 腔并核查防线与隐式假设边界；联动 `/w9-multi-agent-review` 执行 3–5 席跨厂商模拟审稿（容错授权服从 `automation-protocols.md` 第五节 §5.1）；使用 `pdfinfo`/OOXML 只读脚本/正则扫描完成匿名元数据终检 |
