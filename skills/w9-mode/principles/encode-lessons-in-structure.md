# 原则：经验固化进结构（Encode Lessons in Structure）

## 触发时机
当你发现自己第二次纠正同一种 Agent 错误，或同一套高价值工作流在第二个项目里再次复用时。

## 核心要求
1. **能写成脚本校验的，不靠提示词祈祷**：命名一致性、描述字数上限、禁 `fable 5.2` 扫描、脱敏检查、死链校验，全部编码进 `scripts/validate.py` 或自动化测试。
2. **分层沉淀，不堆成巨型规则文件**：
   - 通用判断准绳 → `skills/w9-mode/principles/<slug>.md`；
   - 场景阶段清单 → `skills/w9-mode/playbooks/<slug>.md`；
   - 独立专项能力 → `skills/<name>/SKILL.md`。
3. **同步更新 SSOT**：新增或调整结构后，立即同步 `stack.json`、运行 `validate.py` 与 `install.py`，确保下一轮会话立即可用。

## 典型反模式
- 每次新开会话都重复手打同一段长指令，从不沉淀进 Skill 或校验脚本。
- 把所有历史教训无差别堆进主 `SKILL.md`，导致每次加载膨胀失控。

## 合格判据
同类低级错误通过自动化校验或按需触发的清晰结构被永久拦截，且主入口文件保持精干。
