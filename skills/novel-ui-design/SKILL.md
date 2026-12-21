---
name: novel-ui-design
description: Novel（剧鲸）前端页面的设计流程和视觉规范。需求 spec 写完涉及界面改动时出原型；新建、改版 apps/web 或 apps/web-chat 的页面；用户嫌页面丑、字多、不满意时使用。
---

# Novel 页面设计

## 风格

默认 **Vercel / Geist 风**；阅读类页面（作品、剧本、报告、拆解结果）用**编辑式**。只点名风格，具体怎么做自己发挥。用户想换风格时打开 [`references/style-previews.html`](references/style-previews.html) 给他挑。

落地用项目现有的变量和组件：web-chat 看 `src/app/globals.css`、`src/components/ui/`；web 看 `apps/web/AGENTS.md`。

## 流程

spec 写完、有成块界面改动（新页面、改版、新弹窗）时，提醒一句「要不要先出原型？」，用户说要才出原型。用户直接要改页面时不出原型，走 1、4。原型管好不好用，写完代码的页面管好不好看。

1. **出稿**：加载 `frontend-design`，带上风格和 spec（没有 spec 就用用户的原话）。
   - 原型：按 [`references/prototype.md`](references/prototype.md) 出可交互的单文件 HTML，存 `~/whale/novel-prototypes/<YYYY-MM-DD>-<需求名>/`。spec 里写的布局只当提示，页面层级能少一层就少一层。
   - 写代码：改哪个前端按仓库 `docs/rules/frontend.md`；重做旧页面不读旧代码。
2. **原型评审**：按 prototype.md 派新上下文子代理，扮演真实普通用户在浏览器里实际操作原型，只看好不好用。问题直接改；有几种改法时选普通用户用起来更顺的，写进原型顶部「设计取舍」。
3. **交付**（原型）：打开原型（附评审截图），用户只说满不满意。确认后把要点写进 spec「界面」一节；写代码时原型只当参考。
4. **页面评审**（代码）：写完起服务，按 prototype.md「页面评审」派新上下文子代理用真实页面，看美不美观、符不符合项目风格。问题直接改，改完截图给用户。

## 用户不满意时

按「页面评审」派子代理看实际页面，问题给用户勾选，只改勾选的。改完还不满意，回到需求或换风格重出，不继续调样式。
