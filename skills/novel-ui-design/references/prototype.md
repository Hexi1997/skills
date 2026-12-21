# 原型与评审

## 原型

单文件 HTML，**可交互**：像真产品一样能点着用。Tailwind v4 浏览器版 + web-chat 的 zinc 变量 + Geist 字体，类名和项目一致。

- **能走完主流程**：需求里的典型任务从头点到尾，页面之间用 hash 路由跳转（`#/list`、`#/detail/1`），浏览器后退能回去。
- **真交互**：弹窗真弹出、能关；页签、展开、筛选、下拉真能切；表单能输入，提交后有反馈（toast、列表多一条、进入运行中）；操作改的是内存里的假数据，页面跟着变。
- **假数据**：按 spec 的真实形态写在一个 `data` 对象里（真实长度、真实量级、中英混排），条数够看出多条时的样子。
- **状态**：spec 里出现的状态（空、出错、运行中等）能从右下角控制条切到，也能由操作自然触发；没有的不硬造。
- 不接后端，不写真实业务逻辑；交互用原生 JS 即可，复杂的可用 Alpine.js（`https://cdn.jsdelivr.net/npm/alpinejs@3/dist/cdn.min.js`）。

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

  <!-- 每个页面一个 section[data-route]，按 location.hash 显示；状态相关的块用 data-show 标出 -->
  <main class="mx-auto max-w-6xl px-5 pb-24 pt-8">
    <section data-route="list">
      <div data-show="normal">…</div>
      <div data-show="empty">…</div>
    </section>
    <section data-route="detail">…</section>
  </main>

  <!-- 弹窗用原生 dialog：el.showModal() 打开，el.close() 关闭 -->
  <dialog id="dlg-example" class="m-auto w-[480px] rounded-xl border border-border bg-background p-0 text-foreground backdrop:bg-black/40">…</dialog>

  <!-- 右下角控制条，不属于设计 -->
  <div class="fixed bottom-3 right-3 z-50 flex gap-1 rounded-lg bg-foreground/90 p-1 text-xs text-background shadow-lg">
    <button onclick="document.documentElement.classList.toggle('dark')" class="rounded px-2 py-1 hover:bg-background/15">亮 / 暗</button>
    <select onchange="document.body.dataset.state=this.value" class="rounded bg-transparent px-1">
      <option value="normal">正常</option><option value="empty">空</option><option value="error">出错</option><option value="running">运行中</option>
    </select>
  </div>
  <script>
    // 状态切换
    const sync = () => document.querySelectorAll('[data-show]').forEach(el => el.style.display = el.dataset.show.split(' ').includes(document.body.dataset.state) ? '' : 'none')
    new MutationObserver(sync).observe(document.body, { attributes: true, attributeFilter: ['data-state'] }); sync()
    document.querySelector('select').value = document.body.dataset.state
    // 路由：#/detail/1 → 显示 data-route="detail"，参数自己从 hash 取
    const route = () => { const name = (location.hash.slice(2) || 'list').split('/')[0]; document.querySelectorAll('[data-route]').forEach(el => el.hidden = el.dataset.route !== name) }
    addEventListener('hashchange', route); route()
  </script>
</body>
</html>
```

## 原型评审（只看 UX）

在原型目录起一个静态服务（`python3 -m http.server <端口>`），派新上下文子代理（general-purpose）用浏览器实际操作原型，不给你的设计思路：

```
你是这个功能的真实普通用户，第一次用它。只读，不改文件。
需求文档：<spec 路径>（先通读，弄清你是谁、来这里要办成什么事）
原型：http://localhost:<端口>/prototype.html。用浏览器工具（Claude in Chrome）打开，像真用户一样点：走页面、开关弹窗、填表单、切页签；右下角控制条可切空 / 出错 / 运行中等状态。遇到问题截图存到 <原型目录>/screens/，文件名写清哪一步。

按需求里的典型任务，一件件试着完成，只看好不好用：哪一步找不到入口、看不懂、要多点、要来回跳、容易点错或误解？想要的信息是不是一眼就能找到？
原型的配色、间距、字体不是最终样子，不用评。

输出：问题清单，按影响从大到小排，每条写「位置 / 我遇到了什么（附截图文件名）/ 建议怎么改」；最后一句说整体用起来顺不顺。
```

## 页面评审（写完代码，看 UI）

起本地服务（web-chat 开它自己的端口），派新上下文子代理用浏览器打开真实页面：

```
你是这个功能的真实普通用户。只读，不改文件。
需求文档：<spec 路径>；页面：<本地地址>。用浏览器工具（Claude in Chrome）打开，按需求里的典型任务实际用一遍，亮色、暗色都看（web-chat 切暗色：document.documentElement.classList.toggle('dark')；web：<html data-theme="dark">）。问题截图存到 <截图目录>。

看好不好看：哪里乱、挤、空、刺眼、主次不清、对不齐？项目是 <风格名>，和同一前端的其他页面放在一起协不协调？
顺带记下用的时候卡住的地方。

输出：问题清单，按影响从大到小排，每条写「位置 / 问题（附截图文件名）/ 建议怎么改」。
```
