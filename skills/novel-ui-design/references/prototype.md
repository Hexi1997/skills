# 原型与评审

## 原型

单文件 HTML，双击能开。Tailwind v4 浏览器版 + web-chat 的 zinc 变量 + Geist 字体，类名和项目一致。

- 数据用 spec 里真实形态的假数据（真实长度、真实量级、中英混排）。
- spec 里出现的状态都能切到，没有的不硬造；一块属于多个状态时写 `data-show="error running"`。
- 弹窗直接画成打开的样子放在页面下方，标题注明「弹窗：xxx」。
- 只画界面，交互用最少的 JS 示意。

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
  <!-- 顶部：设计取舍，截图评审时可收起 -->
  <details class="mx-auto max-w-6xl px-5 pt-4 text-[13px] text-muted-foreground">
    <summary class="cursor-pointer">设计取舍</summary>
    <ul class="mt-2 space-y-1"><li>选了什么 · 为什么</li></ul>
  </details>

  <!-- 每个页面 / 弹窗一个 section；状态相关的块用 data-show 标出，没标的所有状态都显示 -->
  <main class="mx-auto max-w-6xl px-5 pb-24 pt-8">
    <div data-show="normal">…</div>
    <div data-show="empty">…</div>
  </main>

  <!-- 右下角控制条，不属于设计 -->
  <div class="fixed bottom-3 right-3 z-50 flex gap-1 rounded-lg bg-foreground/90 p-1 text-xs text-background shadow-lg">
    <button onclick="document.documentElement.classList.toggle('dark')" class="rounded px-2 py-1 hover:bg-background/15">亮 / 暗</button>
    <select onchange="document.body.dataset.state=this.value" class="rounded bg-transparent px-1">
      <option value="normal">正常</option><option value="empty">空</option><option value="error">出错</option><option value="running">运行中</option>
    </select>
  </div>
  <script>
    const sync = () => document.querySelectorAll('[data-show]').forEach(el => el.style.display = el.dataset.show.split(' ').includes(document.body.dataset.state) ? '' : 'none')
    new MutationObserver(sync).observe(document.body, { attributes: true, attributeFilter: ['data-state'] }); sync()
    document.querySelector('select').value = document.body.dataset.state
  </script>
</body>
</html>
```

## 评审

先截图存到原型目录的 `screens/`：每个页面亮色、暗色各一张，每种非正常状态各一张。再派新上下文子代理（general-purpose），不给你的设计思路：

```
你是这个功能的真实普通用户，第一次用它。只读，不改文件。
需求文档：<spec 路径>（先通读，弄清你是谁、来这里要办成什么事）
原型：<prototype.html 路径>（能打开就实际点一遍：展开、切状态、开弹窗）；截图：<screens/ 路径>（逐张看）

按需求里的典型任务，一件件试着完成，边用边记：
- 易用：哪一步找不到入口、看不懂、要多点、要来回跳、容易点错或误解？
- 美观：哪里看着乱、挤、空、刺眼、主次不清？
- 项目风格：项目是 <风格名>，和 web-chat 现有页面放在一起是否协调？哪里显得突兀？

不评功能实现和代码。
输出：问题清单，按影响从大到小排，每条写「位置 / 我遇到了什么 / 建议怎么改」；最后一句说整体用起来顺不顺。
```
