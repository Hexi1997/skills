# Novel 视觉写法

和仓库规则冲突时以仓库为准：web 看 `apps/web/AGENTS.md`（含 shadow-as-border）和 `apps/web/verceldesign.md`，web-chat 看 `apps/web-chat/AGENTS.md`。

## 风格

**Vercel / Geist 风**（参考 Vercel 后台的项目概览、部署详情）：

- 数字、版本、时间、短 id 用 Geist Mono 或 `tabular-nums`；中文不用等宽。
- 页头标题 `tracking-tight`，旁边只放一两个关键状态。
- 状态是小圆点 + 一两个词，颜色只给圆点和状态字。
- 元信息排成「标签 · 值」小字网格，不加分隔线，不抢主内容。

**编辑式**（阅读类页面）：标题层级清楚，正文行宽约 65 字符，段落间距宽，引用和要点靠字号与留白区分，不加框。

## 页面套路

- **概览**：标题 + 一个主按钮；卡片网格，每张突出一个关键指标或状态。
- **详情 / 结果**：顶部结论（最重要的指标或状态 + 一行对比）；下面先列要处理的，每条带依据；正常的收成一行。
- **多版本 / 历史**：当前页用切换条、下拉或弹层，不单独做列表页。
- **低频操作**（上传、导出）：收进 `⋯` 菜单。
- **长列表**：条目超过 6 条要配筛选、分组或折叠。

## web-chat 写法

| 用途 | 写法 |
|---|---|
| 卡片 / 浅底块 | `rounded-xl bg-muted/70 dark:bg-muted/40 p-4`，悬停 `hover:bg-muted` |
| 卡片里的引文块 | `bg-background rounded-lg px-3 py-2.5` |
| 选中 | `border-selected-border` + `bg-muted` |
| 状态色 | `text-emerald-600 dark:text-emerald-400` / `text-amber-600 dark:text-amber-400` / `text-red-600 dark:text-red-400`；中性点 `bg-zinc-400 dark:bg-zinc-500` |
| 页面标题 | `text-2xl font-semibold tracking-tight` |
| 区块标题 / 正文 / 辅助 | `text-sm font-semibold` / `text-[13px]` / `text-xs text-muted-foreground` |
| 主按钮 | `bg-primary text-primary-foreground rounded-md px-3.5 py-2 text-xs font-medium` |
| 次要按钮 | 无边框，`text-muted-foreground hover:bg-muted rounded-md px-2.5 py-1.5 text-xs` |
| 页面容器 | `mx-auto max-w-6xl px-5 pb-10 pt-6 md:px-8 md:pt-10` |

字号不超过 4 级，字重只用 400 / 500 / 600。可选又可悬停的竖排条目间留 `mb-0.5`。

web 用 `globals.css` 的语义变量（`--surface-*`、`--text-*`、`--success-color` 等）。

## 组件

先复用：web-chat 的 `src/components/ui/`、`src/components/skill-bulk/ui.tsx`（`Segmented`、`DialogCloseX`、`ConfirmDialog`）、`src/modules/collab-skills/ui.tsx`；web 用 Arco Design Vue 和 `src/kb/kbPrimitives.css`。技能管理、我的作品是旧写法（卡片带边框），不参考视觉。
