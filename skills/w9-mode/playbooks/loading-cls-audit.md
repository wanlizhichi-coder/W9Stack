# Playbook: 加载过程与 CLS 抖动治理（Loading & CLS Audit）

- **主线**：软件研发（前端性能与体验）
- **适用场景**：网站首屏加载跳动、字体回退折行闪烁、异步横幅顶走按钮、动态数字宽度晃动、Tab/loading 按钮变形或滚动条显隐引发横向位移。
- **直接联动**：[`../../w9-optimize-loading/SKILL.md`](../../w9-optimize-loading/SKILL.md)
- **必读原则**：`fix-root-causes`、`prove-it-works`、`guard-context-and-boundaries`

## 执行步骤

1. **锁定不可降级的测量环境**：强制开启 Slow 3G 限速与禁用缓存，覆盖移动端（`390×844`）与桌面端（`1440×900`）双视口；若宿主内置浏览器不支持 CDP 限速/禁缓存/录屏，立刻切换 Playwright + CDP，严禁在高速网络或命中缓存下凑数。
2. **页面盘点与安全边界**：盘点所有主要页面并对同类动态路由按典型数据态抽样；交互排查避开真实支付、删除等不可逆写操作。
3. **修复前基线采集（改代码前强制完成）**：
   - 录制修复前双端视口与核心流程视频，存放在仓库外 `/tmp/w9-optimize-loading/<project>-<timestamp>/before/`；
   - 通过 `PerformanceObserver` 采集累计 CLS、Session Window CLS 与 `sources` 节点位移；
   - 形成完整基线问题清单（页面 × 视口 × CLS × 触发时机 × 根因）。
4. **逐项根因修复**：
   - 严禁全屏遮罩延迟显屏或脆性写死固定高度等假修复；
   - 针对媒体占位、字体度量对齐、等尺寸骨架屏、`tabular-nums` 等宽数字、稳定 loading 按钮/Tab 占位及 `scrollbar-gutter: stable` 实施根因治理。
5. **同条件复测与前后对比交付**：在完全一致的 Slow 3G 禁缓存双端视口复测、录 After 视频、实看关键截图核查窄屏无溢出截断，确认 `git status` 无临时视频混入后输出前后 CLS 对比表与视频路径。
