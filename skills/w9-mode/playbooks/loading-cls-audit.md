# Playbook: 加载过程与 CLS 抖动治理（Loading & CLS Audit）

- **主线**：软件研发（前端性能与体验）
- **适用场景**：慢速连接禁缓存下，移动端与桌面端页面加载和主要交互流程中的布局偏移排查与根因修复。
- **直接联动**：[`../../w9-optimize-loading/SKILL.md`](../../w9-optimize-loading/SKILL.md)
- **必读原则**：`fix-root-causes`、`prove-it-works`、`guard-context-and-boundaries`

## 执行步骤

1. 按 [`../../w9-optimize-loading/SKILL.md`](../../w9-optimize-loading/SKILL.md) 执行：以慢速连接和禁用缓存，在移动端与桌面端宽度下加载每个页面并点击主要流程。
2. 记录加载期与交互后的每次布局偏移（字体/图像/数据到达跳动、点击前按钮位移、数字更新宽度变化等）。
3. 修复每个问题的根本原因（预留空间、设置尺寸、使用表格数字、保持骨架与实际内容等尺寸），而非遮罩症状。
4. 在相同慢速连接与禁缓存条件下复测双端页面与主要流程，确认偏移已消除。
