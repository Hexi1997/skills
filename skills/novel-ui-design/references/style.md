# Novel 视觉规范

项目没有集中的设计文档，以下是两个前端实际在用的写法，加上用户定下的取向。和仓库里的规则冲突时，以仓库为准：

- `apps/web/AGENTS.md`「交互设计原则」「样式规范」：web（Vue + Arco）的强制规则，含 shadow-as-border、三权重、高代价操作二次确认。
- `apps/web/verceldesign.md`：web 的 Vercel 视觉参考。
- `apps/web-chat/AGENTS.md`：web-chat 的 toast、下拉选择等组件约定。
- `apps/web/eg.design.md` 是另一个项目（像素风）的样例，与本项目风格无关。

## 取向

- **安静**：灰阶为主，靠字重、字号和留白分层级。
- **少线条**：分组优先用留白，其次用浅底色，最后才用细边框。
- **结论在前**：每块先给结论（一个数字或一句话），细节折叠或点进去看（渐进式披露）。
- **数字胜过句子**：能用「3/5」「88%」表达的，不写成一句话。

## 颜色

**web-chat**（`apps/web-chat/src/app/globals.css`，shadcn zinc，暗色是 `<html class="dark">`）

| 用途 | Tailwind 写法 |
|---|---|
| 页面底 | `bg-background` |
| 浅底块 / 卡片 | `bg-muted/70 dark:bg-muted/40`，悬停 `hover:bg-muted dark:hover:bg-muted/70`（亮色只用 `/40` 在白底上几乎看不出卡片范围） |
| 卡片里的小块（引用、证据） | `bg-background rounded-lg px-3 py-2.5`，不用左边竖线 |
| 正文 / 辅助字 | `text-foreground` / `text-muted-foreground` |
| 细边框（确需时） | `border-border` |
| 选中描边 | `border-selected-border`，同时加深底色 `bg-muted` |

**web**（`apps/web/src/styles/globals.css`，暗色是 `[data-theme='dark']`）：底色用 `--surface-quiet / --surface-hover / --surface-selected`、`--panel-subtle`；文字用 `--text-primary/secondary/muted`；描边按 `apps/web/AGENTS.md` 走 `--shadow-border*` 与 `--border-selected`。

**语义色**：只用于状态，且旁边有文字或图标。web-chat 没有语义 token，用 `emerald-600 dark:text-emerald-400`（通过）、`amber-600 dark:text-amber-400`（警告、有错）、`text-destructive`（失败）；web 用 `--success-color / --warning-color / --danger-color`。色块用 `/10` 透明底，如 `bg-amber-500/10`。

## 线条与容器

- 卡片默认**无边框**：`rounded-xl bg-muted/70 dark:bg-muted/40 p-4`（或 `p-5`），靠底色和页面底区分。
- 卡片里不再套带边框或底色的卡片；内部分组用 `space-y-*` 留白。
- 列表行之间不画分割线，用 `gap` 和悬停底色区分；可选中又可悬停的竖排条目之间留 `mb-0.5`（2px）。
- 边框只留给：输入框和下拉框、弹窗、浮层、选中态、虚线的「新建 / 空状态」占位（`border-dashed`）。
- 表格只保留表头下方一条线，不画竖线和每行横线。

## 字号与字重

web-chat 常用写法（字号不超过 4 级）：

| 层级 | 写法 |
|---|---|
| 页面标题 | `text-2xl font-semibold tracking-tight` |
| 区块 / 卡片标题 | `text-sm font-semibold`（大卡片可用 `text-[15px]`） |
| 正文 | `text-[13px]` 或 `text-sm` |
| 辅助字 | `text-xs text-muted-foreground`，最小 `text-[11px]` |
| 关键数字 | `text-2xl font-semibold tabular-nums` |

字重只用 400 / 500 / 600。web 的字号与负字距见 `apps/web/AGENTS.md`。

## 间距、圆角、宽度

- 页面容器（web-chat 参考技能管理页）：`mx-auto max-w-6xl px-5 pb-10 pt-6 md:px-8 md:pt-10`。
- 区块之间 `space-y-6`，卡片之间 `gap-3`，卡片内 `gap-3`、`p-4` / `p-5`。
- 圆角：卡片 `rounded-xl`，按钮和输入 `rounded-md`，标签 `rounded-full` 或 `rounded-md`。共享 token：`--novel-radius-control`（6px）、`--novel-radius-pill`。
- 卡片网格：`grid grid-cols-1 gap-3 sm:grid-cols-2 xl:grid-cols-3`。

## 文案

- 页面标题 8 个字以内，按钮 2～4 个字、用动词（「上传」「跑一次」「重跑这道」）。
- 页面上不放解释用法的句子。确实需要的说明放进 tooltip、空状态或弹窗描述里。
- 同一信息只出现一次，比如标题写了版本，副标题就不再写。
- 用业务语言，id、hash、内部字段名只在用户需要区分时出现，并且截短。

## 按钮

- **主按钮**（一屏一个）：`bg-primary text-primary-foreground hover:bg-primary/90 rounded-md px-3.5 py-2 text-xs font-medium`。
- **次要按钮**：无边框，`text-muted-foreground hover:bg-muted hover:text-foreground rounded-md px-2.5 py-1.5 text-xs`。
- **低频操作**（上传、历史记录、导出）：收进 `⋯` 按钮的 Popover 菜单，不在页头平铺。
- 项目里的 `skillButton` 带边框，新页面优先用上面两种。

## 组件

先复用，再新建：

- **web-chat**：`src/components/ui/`（button、dialog、select、tabs、popover、tooltip、toast、skeleton、switch、checkbox、collapsible）；`src/components/skill-bulk/ui.tsx`（`skillButton`、`Segmented`、`DialogCloseX`、`ConfirmDialog`、`BulkBar`、`WarnNote`）；`src/modules/collab-skills/ui.tsx`（`Badge`、`skillInput`）。
- **web**：Arco Design Vue 组件（不用原生控件）；`src/kb/kbPrimitives.css` 的 `.kb-*` 原语；`globals.css` 的 `.card-surface`、`.empty-state`。

## 参考页面

- web-chat 技能管理：`/collaborative-creation/skills`（`apps/web-chat/src/modules/collab-skills/CollabSkillLibrary.tsx`）。注意它的卡片还带边框，新页面按「线条与容器」去掉。
- web 我的作品：`/works`（`apps/web/src/pages/WorksPreviewPage.vue`）。

## 页面套路

- **概览页**：顶部一行标题和一个主按钮；下面是卡片网格，每张卡片一个大数字加一行辅助字。
- **详情 / 结果页**：顶部一个结论块（一个大数字 + 一行对比 + 一行辅助信息），下面先列「要看的」（出错、变差），每条直接带原文证据；有对比时变好的条目也列出来；全部正常的收成一行名字，点开再看。
- **多次运行 / 多个版本**：用一行横排的切换条（选中项加深底色），不单独做列表页。
- **历史 / 记录**：放在一个次要按钮后面（弹窗或抽屉），不占主页面。
- **长列表**：条目带两个以上字段（标题、状态、时间、指标等）时用卡片；超过 6 条要配筛选、分组或折叠。
