# 界面原型模板与评审

## 原型文件

单个 HTML，双击就能打开，不依赖本地服务。外观贴近 web-chat：Tailwind v4（浏览器版）+ web-chat 的 zinc 变量 + Geist 字体，暗色用 `.dark` 类，和项目一致，写代码时类名能直接参考。

### 骨架

```html
<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>原型 · 需求名</title>
<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500&display=swap">
<style type="text/tailwindcss">
@custom-variant dark (&:where(.dark, .dark *));
@theme inline {
  --color-background: var(--background); --color-foreground: var(--foreground);
  --color-primary: var(--primary); --color-primary-foreground: var(--primary-foreground);
  --color-muted: var(--muted); --color-muted-foreground: var(--muted-foreground);
  --color-border: var(--border); --color-ring: var(--ring); --color-card: var(--card);
  --font-sans: 'Geist', -apple-system, 'PingFang SC', sans-serif;
  --font-mono: 'Geist Mono', ui-monospace, Menlo, monospace;
  --radius-lg: 0.625rem;
}
:root {
  --background: oklch(1 0 0); --foreground: oklch(0.141 0.005 285.823);
  --card: oklch(1 0 0); --primary: oklch(0.21 0.006 285.885); --primary-foreground: oklch(0.985 0 0);
  --muted: oklch(0.967 0.001 286.375); --muted-foreground: oklch(0.552 0.016 285.938);
  --border: oklch(0.92 0.004 286.32); --ring: oklch(0.705 0.015 286.067);
}
.dark {
  --background: oklch(0.141 0.005 285.823); --foreground: oklch(0.985 0 0);
  --card: oklch(0.21 0.006 285.885); --primary: oklch(0.92 0.004 286.32); --primary-foreground: oklch(0.21 0.006 285.885);
  --muted: oklch(0.274 0.006 286.033); --muted-foreground: oklch(0.705 0.015 286.067);
  --border: oklch(1 0 0 / 10%); --ring: oklch(0.552 0.016 285.938);
}
body { @apply bg-background text-foreground font-sans antialiased; }
</style>
</head>
<body data-state="normal">
  <!-- 顶部：A1 的三句，给用户顺带确认；截图评审时可收起 -->
  <details open class="mx-auto max-w-6xl px-5 pt-4 text-[13px] text-muted-foreground">
    <summary class="cursor-pointer">这页要回答的问题（从需求推出，请确认）</summary>
    <ul class="mt-2 space-y-1"><li>回答什么问题：…</li><li>第一眼看什么：…</li><li>主操作：…</li></ul>
  </details>

  <!-- 页面本体：每个页面 / 弹窗一个 <section>，状态相关的块用 data-show 标出 -->
  <main class="mx-auto max-w-6xl px-5 pb-24 pt-8">
    <div data-show="normal">…正常数据…</div>
    <div data-show="empty">…空状态…</div>
    <div data-show="error">…出错…</div>
    <div data-show="running">…运行中…</div>
  </main>

  <!-- 右下角原型控制条：亮暗、状态、宽度（不属于设计本身） -->
  <div class="fixed bottom-3 right-3 z-50 flex gap-1 rounded-lg bg-foreground/90 p-1 text-xs text-background shadow-lg">
    <button onclick="document.documentElement.classList.toggle('dark')" class="rounded px-2 py-1 hover:bg-background/15">亮 / 暗</button>
    <select onchange="document.body.dataset.state=this.value" class="rounded bg-transparent px-1">
      <option value="normal">正常</option><option value="empty">空</option><option value="error">出错</option><option value="running">运行中</option>
    </select>
    <button onclick="document.querySelector('main').classList.toggle('max-w-[400px]')" class="rounded px-2 py-1 hover:bg-background/15">400px</button>
  </div>
  <script>
    // 只显示当前状态的块；没标 data-show 的块所有状态都显示
    const sync = () => document.querySelectorAll('[data-show]').forEach(el => el.style.display = el.dataset.show.split(' ').includes(document.body.dataset.state) ? '' : 'none')
    new MutationObserver(sync).observe(document.body, { attributes: true, attributeFilter: ['data-state'] }); sync()
    document.querySelector('select').value = document.body.dataset.state
  </script>
</body>
</html>
```

### 要求

- **数据**：按 spec 写真实形态的假数据（真实长度的标题、真实量级的数字、中英混排），不要 lorem / 「示例文本」。列表给够条数，能看出多条时的样子。
- **状态**：spec 里出现的状态都要能切到；没有的状态别硬造。一个页面状态多时，`data-show` 可写多个值（`data-show="error running"`）。
- **弹窗**：直接画成打开的样子放在页面下方，标题注明「弹窗：xxx」，不必做真实弹出。
- **范围**：只画界面，不写业务逻辑；交互用最少的 JS 示意（展开收起、切页签），够判断就行。
- 浅底分组优先用 `bg-zinc-100/70 dark:bg-zinc-900/50` 这类无边框浅底，其余写法照 `style.md`。

## 评审子代理

用 Agent 工具派一个新上下文的子代理（general-purpose 即可），先截好图再派。截图至少：每个页面亮色正常态、暗色正常态、400px 宽，以及每种非正常状态各一张。截图用无头 Chrome 或浏览器工具，存到原型同目录的 `screens/`。

提示词模板（按实际替换尖括号部分）：

```
你是界面评审，只读，不改任何文件。

需求文档：<spec 路径>（先通读，理解用户要解决什么问题）
原型：<prototype.html 路径>；截图：<screens/ 路径>（逐张看）
用户的固定偏好：<粘贴 SKILL.md 的四条固定偏好>
点名风格：<风格名>，在这个风格之内挑问题，不要建议换风格。

只审界面和交互，不审功能实现、健壮性、可访问性细节。逐项检查：
1. 原型顶部「这页要回答的问题」三句，和需求文档对得上吗？有没有推错、漏掉的？
2. 第一眼：缩小看，3 秒内能看出第 1 点里的结论吗？有没有会误导人的展示（数字含义不清、把次要结果当主结论）？
3. 层级：主次是否清楚，一屏是否只有一个主按钮，字号层级是否过多。
4. 一致性：同一概念叫法、单位、格式是否统一；同一信息是否出现多次。
5. 偏好：逐条对照固定偏好，有违反就指出位置。
6. 状态：每种状态的展示是否像样；暗色下描边、状态色是否刺眼或看不见；400px 宽是否溢出、叠字。
7. 结构：页面和层级能不能更少（多次运行、历史记录能否收进当前页的切换条或弹层，而不是单独一页）；每个大数字是否只回答一个问题（比如概览卡的大数字是「已发布版本」还是「最近一次」，混了就是误导）；结论和问题之间有没有挡着元信息。

输出（中文，用户看得懂的位置名，不用代码标识）：
- 「明确违规」：违反固定偏好、叫法或单位不一致、信息重复、对比度不足、状态缺失。每条：位置 / 问题 / 改法，各一句。
- 「需要取舍」：涉及信息架构或产品判断、没有唯一正确答案的。每条：位置 / 问题 / 2 个可选方向及各自代价。最多 5 条，按影响排序。
```

拿到结果后：「明确违规」直接改；「需要取舍」按 SKILL.md A3 的顺序自己拍板，写进原型顶部的「设计取舍」，不转给用户；然后重新截图。评审说三句推错了，先改三句，再看原型是否要跟着改。

原型顶部三句下面加一个可折叠小节：

```html
<details class="mx-auto max-w-6xl px-5 pt-2 text-[13px] text-muted-foreground">
  <summary class="cursor-pointer">设计取舍</summary>
  <ul class="mt-2 space-y-1"><li>选了什么 · 为什么</li></ul>
</details>
```
