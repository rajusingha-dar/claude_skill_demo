---
description: Perform a structured code review on the current file. Finds bugs, crashes, security issues, performance problems, and style violations. Use when the user asks to "review", "check", or "find issues" in a file.
---

Review the current file and give me a structured report.

Use this exact format for each issue you find:

---
**[CATEGORY] function_name() — line N**
_Problem:_ Describe what is wrong and why it matters.
_Fix:_ Show the corrected code snippet (keep it short).

---

Categories to check (in this order):
1. **[CRASH]** — inputs that cause exceptions (ZeroDivisionError, IndexError, RecursionError, FileNotFoundError, etc.)
2. **[BUG]** — wrong logic that produces incorrect results silently
3. **[SECURITY]** — unsafe file ops, no input validation, eval/exec usage
4. **[PERF]** — O(n²) where O(n) is possible, repeated computation, no caching
5. **[QUALITY]** — shadowed builtins, unnecessary if/else, dead code, magic numbers
6. **[STYLE]** — PEP8 issues, inconsistent naming, missing type hints

At the end, give a one-paragraph **Summary** with:
- Total issue count by category
- Overall severity rating: LOW / MEDIUM / HIGH / CRITICAL
- The single most important fix to make first
