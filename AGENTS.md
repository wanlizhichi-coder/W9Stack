# AGENTS.md

本仓库是 `W9Stack` 源码唯一真源；`~/.agents/skills/` 仅作发布目标，不要只在运行时目录手改而忘回写本仓库。

## 不可由校验脚本替代的判断规则

1. **组件归属层级**：新增能力先按 [docs/extending.md](docs/extending.md) 判定归属（原则 / 剧本 / 独立技能），优先使用 `scripts/new_component.py` 生成骨架，避免顶层技能膨胀或重复粘贴已有规范（优先相对路径引用）。
2. **克制与范围**：仅改任务直接涉及的文件，不顺手大改无关文档或破坏非 W9Stack 管理的第三方技能。
3. **变更验收**：提交或交付前必须执行 `python3 scripts/validate.py` 与 `python3 -m unittest discover -s tests` 均零错误通过；需要同步至本机时再运行 `python3 scripts/install.py`。
