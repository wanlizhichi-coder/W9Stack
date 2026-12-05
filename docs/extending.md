# W9Stack 持续扩展指南

W9Stack 从第一天起就围绕“小而精、低耦合、可持续成长”设计。当你打磨出新工作流或新工程教训时，请先判断它属于哪一层，再使用脚手架加入仓库。

## 1. 先选对层级（避免过度膨胀）

| 你想沉淀的东西 | 应该放哪一层 | 判据 |
| :--- | :--- | :--- |
| **一条跨任务通用的工程/科研红线** | `Principle` (`skills/w9-mode/principles/<slug>.md`) | 几段话能讲清何时触发、怎么改决策、反例是什么 |
| **一类任务的端到端步骤清单** | `Playbook` (`skills/w9-mode/playbooks/<slug>.md`) | 需要固定的分阶段门禁，并编排多个工具/原则完成 |
| **一个可独立召唤的专业能力/复杂工具流** | `Skill` (`skills/<name>/SKILL.md`) | 离开 `/w9-mode` 也经常单独用 `/name` 召唤（如 `/w9-optimize-loading`） |

## 2. 一键脚手架创建

```bash
# 1) 新增独立 Skill
python3 scripts/new_component.py skill <kebab-name> \
  --summary "一句话描述，≤160字" \
  --category domain

# 2) 新增场景 Playbook（track 可选 engineering | research | cross）
python3 scripts/new_component.py playbook <kebab-name> \
  --track engineering \
  --summary "适用场景一句话描述"

# 3) 新增原则
python3 scripts/new_component.py principle <kebab-name> \
  --group engineering \
  --summary "触发时机与核心要求"
```

脚手架会自动完成：
1. 生成符合 W9Stack 模板的新 Markdown 文件；
2. 自动登记到 [`stack.json`](../stack.json)；
3. 提示你补充 `skills/w9-mode/SKILL.md` 中的触发路由行（如适用）。

## 3. 校验、安装与跨机同步

```bash
# 1) 全量结构、死链、描述预算与脱敏校验
python3 scripts/validate.py

# 2) 实体同步到 ~/.agents/skills/
python3 scripts/install.py

# 3) 如需同步到多台 Mac（自动调用 ~/.agents/sync-skills.sh）
python3 scripts/install.py --sync-macs
```

## 4. 用 `/w9-evolve` 从当前会话复盘提建议并沉淀

完成一次复杂任务、遇到反复报错或纠正过 Agent 行为后，直接调用：

```text
/w9-evolve 复盘当前会话，提出 W9Stack 的改进建议
```

`/w9-evolve` 会从当前会话（或指定 T3 线程）提取真实踩坑与纠偏信号，按「策略门禁 / 工具脚本 / 路由缺口」多视角只读审计并用 7 条防膨胀准绳过滤，输出「建议采纳 / 脚本加固 / 已过滤」分级提案表；等你勾选拍板后再执行最小改动、全量校验与同步安装。
