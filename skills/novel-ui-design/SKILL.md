---
name: novel-ui-design
description: Novel（剧鲸）前端页面的设计流程和视觉规范。需求 spec 写完涉及界面改动时出原型；新建、改版 apps/web 或 apps/web-chat 的页面；用户嫌页面丑、字多、不满意时使用。
---

# Novel 页面设计

## 风格

默认 **Vercel / Geist 风**；阅读类页面（作品、剧本、报告、拆解结果）用**编辑式**。只点名风格，具体怎么做自己发挥。用户想换风格时打开 [`references/style-previews.html`](references/style-previews.html) 给他挑。

落地用项目现有的变量和组件：web-chat 看 `src/app/globals.css`、`src/components/ui/`；web 看 `apps/web/AGENTS.md`。

## 参考库

[`references/gallery/gallery.md`](references/gallery/gallery.md)：用户认可过的页面截图和「好在哪」。出稿时挑 1～2 张附上，不给代码。用户认可页面时问一句「加入参考库吗」。

## 流程

spec 写完、有成块界面改动（新页面、改版、新弹窗）时，提醒一句「要不要先出原型？」，用户说要才出原型。用户直接要改页面时不出原型，走 1、2、5。

1. **三句**：每个页面和弹窗写「回答什么问题、第一眼看什么、主操作是什么」，具体到业务。
2. **出稿**：加载 `frontend-design`，带上风格、三句、参考库截图。
   - 原型：按 [`references/prototype.md`](references/prototype.md) 出单文件 HTML，存 `~/whale/novel-prototypes/<YYYY-MM-DD>-<需求名>/`。spec 里写的布局只当提示，页面层级能少一层就少一层。
   - 写代码：改哪个前端按仓库 `docs/rules/frontend.md`；重做旧页面不读旧代码。
3. **评审**（原型）：按 prototype.md 派新上下文子代理看截图评审。明确违规直接改；取舍自己拍板（第一眼更清楚 > 参考库先例 > 更简单），写进原型顶部「设计取舍」。
4. **交付**（原型）：打开原型和截图，用户只说满不满意。确认后把要点写进 spec「界面」一节；写代码时原型只当参考。
5. **自查**（代码）：起服务截亮、暗、400px 宽、各状态；一屏一个主按钮；缩小看 3 秒内能看出结论。web-chat 直接开它自己的端口，暗色 web-chat 加 `.dark`、web 用 `data-theme="dark"`。

## 用户不满意时

派子代理评审实际页面，问题给用户勾选，只改勾选的。改完还不满意，回到三句或换风格重出，不继续调样式。
