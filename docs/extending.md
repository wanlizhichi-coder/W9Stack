# W9Stack 组件层级选择判据

| 想沉淀的内容 | 放哪一层 | 判断依据 |
| :--- | :--- | :--- |
| **跨任务通用的工程/科研红线** | `Principle` (`skills/w9-mode/principles/<slug>.md`) | 几段话能讲清触发时机、核心要求、典型反模式与合格判据；不单独建顶层 Skill |
| **一类任务的端到端阶段清单** | `Playbook` (`skills/w9-mode/playbooks/<slug>.md`) | 需要固定的分阶段门禁，并编排多个工具或原则完成 |
| **可独立召唤的专业能力/工具流** | `Skill` (`skills/<kebab-name>/SKILL.md`) | 离开 `/w9-mode` 也高频单独 `/name` 召唤 |

> 新增组件优先运行 `python3 scripts/new_component.py --help` 查看脚手架参数；全部结构、枚举、脱敏与禁 `fable 5.2` 约束由 `scripts/validate.py` 与 `tests/test_w9stack.py` 自动强制执行。
