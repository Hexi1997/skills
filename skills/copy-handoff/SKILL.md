---
name: copy-handoff
description: Use when the user wants to hand off the current task to a new conversation (another Claude Code / Codex session) and asks for the handoff copied to the clipboard instead of written to a file (用户提到 "交接"、"写个交接"、"复制交接内容"、"换个对话继续"、"上下文快满了，交接一下"、"handoff"、"copy-handoff"). Writes a self-contained Markdown handoff from the current conversation and the live repo state, pipes it straight to the clipboard, and creates no intermediate files.
---

# copy-handoff

把**当前对话正在做的事**写成一份 Markdown 交接，直接写进剪贴板。用户开一个新对话，粘贴进去就能接着做。

- **不落文件**：用 heredoc 直接管道给剪贴板命令，不写临时文件，也不往仓库、`docs/`、scratchpad 里存任何东西。
- **不读对话记录文件**：内容由当前对话的 AI 根据自己的上下文来写，交接里的状态以现场核对的结果为准。
- **接收方没有任何上下文**：没看过这次对话，也不知道「上面说的」是什么。交接必须自成一体。

## 流程

1. **核对现场**（写交接之前做，不凭记忆写状态）：
   - 每个涉及的仓库 / worktree：`git rev-parse --show-toplevel`、`git status --short --branch`、`git log --oneline -5`，以及未推送的提交（`git log @{upstream}..HEAD --oneline`）；
   - 本对话启动的常驻进程（dev server、watch 等）：确认还活着，记下 PID、端口、日志路径；
   - 本对话创建的外部产物：文档链接、任务 / 记录 id、本地数据库里改过的数据。
   只核对本次任务涉及的东西，不要把整个机器的状态都列出来。
2. **按下面的模板写**。用户指定了交接范围或下一步（"只交接 X"、"下个对话去做 Y"），就按用户说的写。
3. **复制**：直接管道给剪贴板命令，见下面「复制命令」。macOS 上**必须关掉沙箱执行**（Claude Code 里用 `dangerouslyDisableSandbox: true`）：在沙箱里执行不会报错，但写不进系统剪贴板。
4. **检查并汇报**：用 `LANG=en_US.UTF-8 pbpaste | head -5` 和 `pbpaste | wc -m` 确认剪贴板里是这次的内容。然后在对话里只回复：已复制、多少字、各节的标题、下一步第一件事是什么。**不要把整份交接再贴一遍**，用户要看时再贴。

## 交接模板

````markdown
# 交接：<一句话说清任务>

> 这是上一个对话的交接，你没有那次对话的上下文。先按「当前状态」核对实际情况（git、进程、数据），对不上时以实际情况为准；之前对话里用户给过的授权不延续，commit / push / 部署 / 删除 / 发消息等操作照常先问用户。

## 目标
用户要什么、为什么要做。关键要求引用用户原话。

## 已定的决策
1. 用户确认过的做法，附原因或用户原话
2. 讨论过、被否掉的方案，说明为什么否（防止下个对话又提一遍）

## 本次对话里用户提的约束
只写这次对话里用户临时说的要求。CLAUDE.md / AGENTS.md、仓库规则文档里已经有的不要重复。

## 当前状态
- 仓库 / worktree：绝对路径，分支，最新提交 `<hash> <subject>`，已推送 / 未推送
- 未提交的改动：哪些文件，改到哪一步
- 运行中的进程：用途、PID、端口、日志路径；是谁启动的，能不能停
- 环境和数据：连的哪个库，改过哪些数据（id），有没有写过共享环境
- 外部产物：文档、任务、PR 的链接或 id

## 已完成并验证
1. 做了什么，用什么方法验证的（测试命令、看了什么页面、查了什么数据），结果如何

## 下一步
1. 第一件事要具体到能直接动手：在哪个文件改什么，或者跑哪条命令
2. …

## 坑和已排除的路
- 试过、失败了的做法，以及失败原因
- 容易踩的坑（报错原文 + 解决办法）

## 等用户回答的问题
1. …

## 关键文件
- `绝对路径:行号` — 一句话说明这里是什么
````

**哪一节没内容就整节删掉**，不要留空标题，也不要写「无」。

## 写法要求

- 默认中文，用户另有要求时换语言。
- 写成一份能独立读懂的文档：用绝对路径、完整 id、完整 URL、具体日期；不写「上面那个」「刚才的方案」「前面说的」。
- 引用代码位置写 `path:line`，不贴大段代码；只有关键的几行（函数签名、格式样例、报错原文）才贴。
- 不复述对话过程，只写结论、状态和下一步。但用户的原话要保留：决策和约束引用原话，比转述更不容易走样。
- 把实际状态和计划分开写：做完的写进「已完成」，没做的写进「下一步」，不能把计划写成已完成。
- 不写密钥、口令、带密码的连接串、token；需要时写「在 `<文件>` 的 `<变量名>`」。
- 篇幅尽量控制在 150 行以内。超过的话，说明在复述过程，回头删掉过程。

## 复制命令

Markdown 原样复制成纯文本，不转富文本。heredoc 的结束标记用 `HANDOFF_EOF`，并加引号，防止正文里的 `$`、反引号被 shell 展开：

```bash
handoff_copy() {
  if   command -v pbcopy   >/dev/null 2>&1; then LANG=en_US.UTF-8 pbcopy      # macOS（需关沙箱）
  elif command -v wl-copy  >/dev/null 2>&1; then wl-copy                      # Linux/Wayland
  elif command -v xclip    >/dev/null 2>&1; then xclip -selection clipboard   # Linux/X11
  elif command -v clip.exe >/dev/null 2>&1; then clip.exe                     # WSL
  else cat; echo "[no clipboard tool found — printed above]" >&2; fi
}
handoff_copy <<'HANDOFF_EOF'
<完整交接 Markdown>
HANDOFF_EOF
```

## Common Mistakes

- **在沙箱里执行 pbcopy**：看起来成功，剪贴板其实没变，用户粘贴出来的是旧内容。复制后一定要用 `pbpaste` 检查。
- **凭记忆写状态**：以为已经推送了、服务还在跑，实际不是。先核对现场再写。
- **把整份交接再贴到对话里**：用户要的是剪贴板里的内容，聊天里只需要回复一个简短摘要。
- **写成对话复述**：接收方需要的是能直接动手的状态和下一步，不需要知道这次对话是怎么一步步走过来的。
- **漏掉被否掉的方案**：下个对话很可能又提一遍，浪费用户一轮。
- **暗示授权会延续**：「用户已经同意 push」不能写进交接当作授权；下个对话照常要先问。
