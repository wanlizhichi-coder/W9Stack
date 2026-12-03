# AGENTS.md — W9Stack 仓库协作规范

本文件约定在 `W9Stack` 仓库内开发、扩展、校验与发布时的强制规则。

## 1. 仓库定位与单一真源（SSOT）

- 本仓库是 `W9Stack` 全部技能、Playbook、原则与配套脚本的**唯一源码真源**。
- 仓库清单 [`stack.json`](stack.json) 记录所有受管 Skill、Playbook 与 Principle 的元数据；新增、重命名或删除组件时必须同步更新 `stack.json` 与 `README.md`。
- 运行时目录 `~/.agents/skills/` 仅作为发布目标，通过 `python3 scripts/install.py` 从本仓库同步写入，**不要只在 `~/.agents/skills/` 手改 W9Stack 技能而忘回写本仓库**。

## 2. Skill 编写与同步硬约束

所有位于 `skills/<name>/SKILL.md` 的顶层技能必须满足：
1. 必须包含合法 YAML Frontmatter，至少含 `name`、`description`、`disable-model-invocation: true`。
2. `name` 必须与所在目录名完全一致（kebab-case）。
3. `description` 必须为单行简洁中文或英文，长度 **≤ 160 字符**，避免挤占宿主的自动触发描述预算。
4. 默认全部设置 `disable-model-invocation: true`（手动 `/skill` 触发），不占用全局自动触发名额。
5. 原则文件统一放在 `skills/w9-mode/principles/<slug>.md`，Playbook 统一放在 `skills/w9-mode/playbooks/<slug>.md`，不在顶层平铺原则 Skill。

## 3. 多模型与安全脱敏红线

- **禁 `fable` 红线**：任何提示词、默认角色配置或替代候选池中严禁出现 `fable` 系列模型。
- **跨宿主中立**：不得硬编码 Cursor 专属路径（如 `~/.cursor/rules/*.mdc`）作为唯一配置路径；模型配置统一读取 `~/.agents/w9stack-models.yaml`。
- **绝对脱敏**：本仓库可能托管至 GitHub，严禁写入真实 API Key、Token、密码、私密内网 IP、客户/同事隐私信息，以及个人本机绝对路径（如 `/Users/<username>/...`，统一改用 `~/` 或 `<REPO_ROOT>`）。

## 4. 变更验收门禁

提交任何修改前，必须实际执行并通过以下检查：

```bash
python3 scripts/validate.py
```

若需要同步生效至本机运行环境，再执行：

```bash
python3 scripts/install.py --dry-run
python3 scripts/install.py
```

安装脚本采用**实体同步复制**（绝不生成绝对路径软链），并在受管技能目录下写入 `.w9stack-managed` 标记，确保与原版 `pstack` 及其他第三方技能和平共存。
