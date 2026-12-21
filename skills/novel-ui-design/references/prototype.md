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
  <!-- 顶部：三句 + 设计取舍，截图评审时可收起 -->
  <details open class="mx-auto max-w-6xl px-5 pt-4 text-[13px] text-muted-foreground">
    <summary class="cursor-pointer">这页要回答的问题</summary>
    <ul class="mt-2 space-y-1"><li>回答什么问题：…</li><li>第一眼看什么：…</li><li>主操作：…</li></ul>
  </details>
  <details class="mx-auto max-w-6xl px-5 pt-2 text-[13px] text-muted-foreground">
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
    <button onclick="document.querySelector('main').classList.toggle('max-w-[400px]')" class="rounded px-2 py-1 hover:bg-background/15">400px</button>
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

先截图存到原型目录的 `screens/`：每个页面亮色、暗色、400px 宽各一张，每种非正常状态各一张。再派新上下文子代理（general-purpose），不给你的设计思路：

```
你是界面评审，只读，不改文件。
需求文档：<spec 路径>（先通读）
原型：<prototype.html 路径>；截图：<screens/ 路径>（逐张看）
固定偏好：<粘贴 SKILL.md 的固定偏好>
风格：<风格名>，在这个风格之内挑问题。

只审界面和交互，逐项看：
1. 顶部三句和需求对得上吗，有没有推错、漏掉的？
2. 缩小看 3 秒内能看出结论吗？有没有误导人的展示？
3. 主次清楚吗，一屏是否只有一个主按钮，字号是否超过 4 级？
4. 同一概念叫法、单位是否统一，同一信息是否重复？
5. 逐条对照固定偏好。
6. 各状态像样吗？暗色是否刺眼或看不见？400px 是否溢出？
7. 页面和层级能不能更少？每个大数字是否只回答一个问题？

输出：「明确违规」每条写位置 / 问题 / 改法；「需要取舍」最多 5 条，每条写两个方向及代价。
```

评审说三句推错了，先改三句，再看原型要不要跟着改。
