---
description: Generate a git commit message in Conventional Commits format from the current git diff. Use when the user has made changes and wants a well-structured commit message.
---

Look at all the current git changes (staged and unstaged) in this repository.

Then write a commit message following the Conventional Commits specification:

1. **First line** — `<type>(<scope>): <short imperative summary>` (max 72 chars)
   - type: feat | fix | refactor | docs | test | chore | style | perf
   - scope: the file or module changed (e.g. calculator, utils, main)
   - summary: imperative mood, lowercase, no period at end

2. **Blank line**

3. **Body** (optional, only if changes need explanation)
   - Explain WHY the change was made, not WHAT was changed (the diff shows that)
   - Wrap at 72 characters

After writing the message, also show the git command to commit with it.
