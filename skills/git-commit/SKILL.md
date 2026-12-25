---
name: git-commit
description: Use when the user asks to commit (用户提到 "提交"、"commit 一下"、"提交改动"、"/git-commit") without also asking to push — commit-and-push goes to git-commit-and-push. Commits all current changes as one Conventional Commit with an English message, and stops before anything that rewrites history.
---

# git-commit

把当前改动提交成**一个** Conventional Commit。只提交，不 push。

## 授权

用户这句「提交」就是本次 commit 的授权，直接做。不是用户发起的提交（比如自己做完改动想顺手提交）先问用户。

这句授权只覆盖「新增一个 commit」。push、amend、rebase、reset、改 git config 都不在里面。

## 流程

1. **看现场**：`git status --porcelain`、`git diff`、`git diff --staged`，`git log --oneline -5` 看仓库习惯。
   - 工作区和暂存区都干净 → 报告「没有可提交的改动」，结束。
   - 正在 merge / rebase / cherry-pick → 停下，说明状态，等用户决定。
   - detached HEAD → 停下，告诉用户当前不在任何分支上。
2. **定范围**：默认把**全部改动**放进这一个 commit：已跟踪文件的所有改动，加上本次任务新建的文件。用户点名要拆分或只提交部分文件时，才按用户说的来。
   以下未跟踪文件不加，在汇报里列出来：
   - 来历不明的文件：`.DS_Store`、别人的临时文件、和本次任务无关的生成物；
   - 像密钥的文件：新增的 `.env*`、`credentials*`、私钥、`.claude/settings.local.json`。仓库里已跟踪的配置文件，按该仓库自己的规则处理。
3. **写 message**：从**实际 diff** 判断改动，不要照抄文件名。
   - 格式：`<type>(<scope>): <subject>`。type 取 `feat` / `fix` / `docs` / `style` / `refactor` / `perf` / `test` / `build` / `ci` / `chore` / `revert`；scope 取受影响的模块，说不清时省略。
   - **所有部分都用英文**（type、scope、subject、body、footer），哪怕仓库历史是中文。用户明确要求其他语言时才换。
   - subject 用祈使句、现在时，72 字符以内。
   - 改动涉及多个方面，或「为什么改」从 diff 看不出来时，补 body，写原因和影响。
   - 破坏性变更用 `type!:` 或 `BREAKING CHANGE:` footer。
4. **提交**：用 `git add <路径>` 精确暂存第 2 步定下的文件，然后用 heredoc 提交：

   ```bash
   git commit -m "$(cat <<'EOF'
   <type>(<scope>): <subject>

   <body>
   EOF
   )"
   ```

5. **验收**：退出码非 0（典型：pre-commit / commit-msg hook 失败）→ 报告失败输出；修好后**重新提交一个新 commit**。hook 只能靠修好问题过关，`--no-verify` 和 amend 都不用。
6. **汇报一行**：`<subject> <short-hash>`，提交了几个文件；有没纳入的文件就一起列出。
