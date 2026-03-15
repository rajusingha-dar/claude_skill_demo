# Claude Code Skills — Complete In-Depth Tutorial

> A detailed walkthrough of what Claude Code Skills are, how they work under the hood,
> how we built and debugged this demo project, and how you can create your own skills
> from scratch.

---

## Table of Contents

1. [What Is a Skill?](#1-what-is-a-skill)
2. [How Claude Discovers and Loads Skills](#2-how-claude-discovers-and-loads-skills)
3. [The Two Storage Locations — And Why They Exist](#3-the-two-storage-locations--and-why-they-exist)
4. [The `.claude/skills/` vs `.claude/commands/` Question](#4-the-claudeskills-vs-claudecommands-question)
5. [Anatomy of a Skill File](#5-anatomy-of-a-skill-file)
6. [This Project's Skill Files — Explained Line by Line](#6-this-projects-skill-files--explained-line-by-line)
7. [The Demo App — What We Practice Skills On](#7-the-demo-app--what-we-practice-skills-on)
8. [Full Walkthrough — What We Did in This Session](#8-full-walkthrough--what-we-did-in-this-session)
9. [How Claude Executes a Skill Internally](#9-how-claude-executes-a-skill-internally)
10. [Writing Your Own Skill — Step by Step](#10-writing-your-own-skill--step-by-step)
11. [Project Folder Structure — Explained](#11-project-folder-structure--explained)
12. [Quick Reference Cheat Sheet](#12-quick-reference-cheat-sheet)

---

## 1. What Is a Skill?

A **skill** in Claude Code is a reusable slash command backed by a plain Markdown file.

When you type `/summarize` in Claude Code chat, Claude reads the corresponding `.md` file,
treats its contents as a prompt, and executes that prompt against your current context
(the file you have open, your selected code, your conversation history, etc.).

Think of skills as **saved macros for prompts** — the same way a keyboard macro saves
a sequence of keystrokes, a skill saves a sequence of instructions you would otherwise
have to type manually every single time.

### Without skills

```
You: "Review this file for bugs. Check for ZeroDivisionError, IndexError,
     wrong logic, security issues, performance problems, PEP8 violations,
     and give me each issue in a structured format with the function name,
     line number, what is wrong, and how to fix it."
```

You type this every time. The wording drifts. Teammates use different prompts.
Output is inconsistent.

### With skills

```
You: /review
```

Same prompt. Every time. For every file. For every teammate.

---

## 2. How Claude Discovers and Loads Skills

When Claude Code starts a session in a project directory, it automatically scans two
locations for skill files:

```
~/.claude/commands/       ← global skills (your personal library)
<project>/.claude/commands/   ← project-level skills (shared with your team)
```

Any `.md` file it finds in these directories is registered as a slash command.
The **filename** (without `.md`) becomes the command name.

| File | Command |
|---|---|
| `.claude/commands/summarize.md` | `/summarize` |
| `.claude/commands/review.md` | `/review` |
| `.claude/commands/test-runner.md` | `/test-runner` |
| `~/.claude/commands/deploy.md` | `/deploy` (available everywhere) |

Claude reads the file contents into memory at session start. When you invoke
`/summarize`, Claude injects that file's contents as the prompt instruction and
executes it.

---

## 3. The Two Storage Locations — And Why They Exist

### Global: `~/.claude/commands/`

- Lives in your home directory (`~` = `C:\Users\YourName` on Windows)
- Available in **every project** you open
- Personal to you — not committed to any repo
- Use this for skills that apply everywhere: `/commit`, `/review`, `/summarize`

### Local: `<project>/.claude/commands/`

- Lives inside the project folder, inside a `.claude` directory
- Only available when you are working in **this specific project**
- Gets committed to git — your whole team gets these skills automatically
- Use this for project-specific skills: `/deploy-to-staging`, `/run-migrations`, `/check-feature-flag`

### When to use which

| Skill type | Where to put it |
|---|---|
| Generic (review, summarize, commit) | `~/.claude/commands/` — global |
| Project-specific (deploy, seed-db) | `.claude/commands/` — local, committed |
| Team standard (code style checker) | `.claude/commands/` — local, so everyone gets it |
| Personal preference (my-format-style) | `~/.claude/commands/` — global, stays personal |

---

## 4. The `.claude/skills/` vs `.claude/commands/` Question

> "We have both `.claude/skills/` and `.claude/commands/` in this project with the
> same files in both. Why? Do we need both?"

**Short answer: No. You only need `.claude/commands/`. You can delete `.claude/skills/`.**

Here is the full explanation:

### How this happened

When this project was originally created, the skill files were placed in `.claude/skills/`:

```
.claude/
└── skills/
    ├── summarize.md    ← placed here originally
    ├── review.md
    ├── commit.md
    └── test-runner.md
```

When you typed `/summarize`, Claude Code returned:

```
Unknown skill: summarize
```

This happened because **Claude Code does not read `.claude/skills/` as a commands
source**. That directory is not part of the automatic skill discovery mechanism.

### The fix

We copied all four files into `.claude/commands/`:

```
.claude/
├── skills/             ← original location (NOT read by Claude Code)
│   ├── summarize.md
│   ├── review.md
│   ├── commit.md
│   └── test-runner.md
│
└── commands/           ← correct location (READ by Claude Code)
    ├── summarize.md    ← copied here → /summarize now works
    ├── review.md       ← copied here → /review now works
    ├── commit.md       ← copied here → /commit now works
    └── test-runner.md  ← copied here → /test-runner now works
```

After copying, `/summarize` started working immediately.

### What to do now

**The `.claude/skills/` folder is now redundant.** It is a leftover from before the fix.
You can safely delete it:

```bash
rm -rf .claude/skills/
```

The only authoritative copy of the skill files is in `.claude/commands/`.

### Why `.claude/skills/` exists as a name at all

The name `skills` in this project was used as a human-readable label — the idea was
"this folder holds our skills". But Claude Code does not know or care about that name.
It only scans `commands/` (and the equivalent global `~/.claude/commands/`). The folder
name `skills` has no special meaning to Claude Code — it is just a regular directory.

### Advanced: the new SKILL.md format (optional)

There is a newer, more powerful skill format where each skill gets its own subdirectory:

```
.claude/skills/
└── summarize/
    ├── SKILL.md         ← main instructions (frontmatter + prompt)
    ├── examples/        ← optional: example input/output files
    └── supporting.md    ← optional: reference material Claude can read
```

This format supports extra features like running the skill in a subagent, restricting
which tools it can use, and bundling reference documents alongside the skill. But for
most use cases, a simple `.claude/commands/name.md` flat file is all you need.

**For this project: delete `.claude/skills/`, keep `.claude/commands/`.**

---

## 5. Anatomy of a Skill File

Every skill file is a Markdown file with two parts:

```
---
description: One sentence explaining what this skill does and WHEN to use it.
---

[The prompt — instructions Claude follows when you invoke this skill]
```

### The frontmatter block (`---`)

The YAML frontmatter between the `---` markers is metadata. The key field is
`description`. This serves two purposes:

1. **Auto-trigger hint** — Claude reads this to decide whether to *suggest* the skill
   automatically when your message matches (e.g. if you say "explain this file", Claude
   might suggest `/summarize` because the description says "Use when the user says
   explain this").

2. **Skill index** — Claude Code uses this to build the list of available skills shown
   in the UI and in the system context.

### The prompt body

Everything after the frontmatter is the instruction Claude executes. You can use:

- Plain English instructions
- Numbered steps
- Markdown formatting rules (tell Claude to output in a specific format)
- Code block examples (show Claude what output should look like)
- Conditional instructions ("if the file has no functions, say so")

The prompt is executed with full awareness of your current context:
your open file, any selected text, and the conversation so far.

---

## 6. This Project's Skill Files — Explained Line by Line

### `/summarize` — `.claude/commands/summarize.md`

```markdown
---
description: Summarize what a file does — explain every function in plain English,
how they relate, and any non-obvious behavior. Use when the user says "explain this",
"what does this do", or "walk me through".
---

Read the current file and give me a clear, plain-English summary.

Structure your response like this:

## File: `<filename>`
**Purpose in one sentence:** ...

## Functions
| Function | What it does | Inputs | Returns | Side effects |
...

## How They Fit Together
...

## Non-Obvious Behavior
...

## One-Line Mental Model
Complete this sentence: "This file is responsible for ________."
```

**Why it is written this way:**

- The `description` tells Claude this skill is for "explain this / what does this do"
  requests, enabling auto-suggestion.
- The structured output format (table + sections) forces consistent output every time.
  Without this, Claude might write a paragraph one day and bullet points the next.
- The "Non-Obvious Behavior" section specifically asks for bugs and edge cases — things
  a reader might miss on a quick scan.
- The "One-Line Mental Model" forces Claude to distill everything into one sentence,
  which is useful as a quick reference.

---

### `/review` — `.claude/commands/review.md`

```markdown
---
description: Perform a structured code review on the current file. Finds bugs, crashes,
security issues, performance problems, and style violations.
---

Review the current file and give me a structured report.

Use this exact format for each issue you find:

---
**[CATEGORY] function_name() — line N**
_Problem:_ ...
_Fix:_ ...
---

Categories to check (in this order):
1. [CRASH] — inputs that cause exceptions
2. [BUG] — wrong logic that produces incorrect results silently
3. [SECURITY] — unsafe file ops, eval/exec usage
4. [PERF] — O(n²) where O(n) is possible
5. [QUALITY] — shadowed builtins, dead code, magic numbers
6. [STYLE] — PEP8 issues, inconsistent naming, missing type hints

At the end, give a one-paragraph Summary with:
- Total issue count by category
- Overall severity rating: LOW / MEDIUM / HIGH / CRITICAL
- The single most important fix to make first
```

**Why it is written this way:**

- The category list (CRASH → BUG → SECURITY → PERF → QUALITY → STYLE) defines
  **priority order**. The most dangerous issues come first. This prevents Claude from
  spending the first paragraph on style and burying a crash bug at the bottom.
- The `[CATEGORY] function_name() — line N` format makes issues immediately navigable.
  You can jump to the line number directly from the output.
- The severity rating + "single most important fix" forces prioritization. A review
  that lists 15 issues equally is less useful than one that tells you where to start.
- Specifying `_Problem:_` and `_Fix:_` for each issue means you always get an
  actionable fix, not just a complaint.

---

### `/commit` — `.claude/commands/commit.md`

```markdown
---
description: Generate a git commit message in Conventional Commits format from the
current git diff.
---

Look at all the current git changes (staged and unstaged) in this repository.

Then write a commit message following the Conventional Commits specification:

1. First line — `<type>(<scope>): <short imperative summary>` (max 72 chars)
   - type: feat | fix | refactor | docs | test | chore | style | perf
   - scope: the file or module changed
   - summary: imperative mood, lowercase, no period at end

2. Blank line

3. Body (optional, only if changes need explanation)
   - Explain WHY, not WHAT (the diff shows the what)

After writing the message, also show the git command to commit with it.
```

**Why it is written this way:**

- Specifying Conventional Commits format ensures the output is parseable by tools like
  `semantic-release`, changelogs generators, and PR automation.
- Listing the valid `type` values prevents Claude from inventing types like `update`
  or `change`.
- "Explain WHY, not WHAT" is a non-obvious rule that produces much better commit
  messages. Most developers write "changed the for loop to use sum()" — but the useful
  message is "simplify average() to use Python built-in sum()".

---

### `/test-runner` — `.claude/commands/test-runner.md`

```markdown
---
description: Generate a complete pytest test file for the current Python file. Covers
happy path, edge cases, and known bugs marked as xfail.
---

Read the current file and generate a complete pytest test file for it.

Follow these rules:

1. File naming: if source is calculator.py, test file is test_calculator.py
2. One test function per source function — name them test_<function>_<scenario>
3. Three tiers of tests per function:
   - # Happy path — normal inputs that should work
   - # Edge cases — boundary values (0, empty list, None, negative numbers)
   - # Known bugs — use @pytest.mark.xfail(reason="...") for existing bugs
4. Imports — start with: import pytest / from calculator import *
5. Show the terminal command to run the tests after the code
6. Briefly explain any xfail test
```

**Why it is written this way:**

- The three-tier test structure (happy path / edge cases / known bugs) is a
  professional testing pattern. Without it, most auto-generated tests only cover the
  happy path.
- `@pytest.mark.xfail` for known bugs is brilliant: it documents that a bug *exists*,
  tests that it *still* exists (so you notice when it is fixed), and does not fail your
  CI. It turns bugs into tracked, living documentation.
- Specifying exact naming conventions (`test_<function>_<scenario>`) makes the test
  file readable and consistent.

---

## 7. The Demo App — What We Practice Skills On

The `demo_app/` folder contains a small Python application with **intentional bugs and
quality issues**. It is a safe sandbox where every skill has something real to work on.

### `calculator.py`

11 mathematical functions: add, sub, mul, div, power, average, percentage, is_even,
factorial, celsius_to_fahrenheit, fibonacci.

**Intentional issues planted:**
- `div(a, b)` — no zero-check → `ZeroDivisionError`
- `average(lst)` — crashes on empty list
- `percentage(part, whole)` — crashes if `whole == 0`
- `factorial(n)` — infinite recursion for negative inputs
- `celsius_to_fahrenheit(c)` — uses `+30` instead of `+32` (silent wrong answer)
- `power(x, n)` — wrong result for negative exponents (returns 1 silently)
- `is_even(n)` — unnecessary `if/else` for a boolean return
- `fibonacci(n)` — no memoization (performance issue)

### `utils.py`

String and file utility functions: readfile, writefile, load_json, save_json,
file_exists, get_extension, clean_string, truncate, repeat_string, count_words,
is_palindrome, format_name.

**Intentional issues planted:**
- `readfile(path)` — no existence check before open → `FileNotFoundError`
- `load_json(path)` — file handle never closed (resource leak)
- `clean_string(s)` — only removes double spaces, not triple+
- `truncate(text, max)` — `max` shadows the Python built-in `max()`
- `repeat_string(s, n)` — manual loop instead of `s * n`
- `count_words(sentence)` — splits on single space, wrong for multiple spaces
- `is_palindrome(word)` — manual character reversal instead of `word[::-1]`
- `TIMEOUT = 30` — unexplained magic number

### `main.py`

Entry point that imports and demos both modules. Contains commented-out lines that
intentionally trigger each crash bug when uncommented — a safe way to observe each
failure without crashing the whole program.

---

## 8. Full Walkthrough — What We Did in This Session

This section documents exactly what happened in our session, in order.
It is the most concrete illustration of how skills work in practice.

### Step 1 — The Problem: `/summarize` Not Working

The user typed `/summarize` and got:

```
Unknown skill: summarize
```

**Why this happened:**

The skill files existed, but they were in the wrong directory:

```
.claude/
└── skills/          ← NOT scanned by Claude Code
    ├── summarize.md
    ├── review.md
    ├── commit.md
    └── test-runner.md
```

Claude Code scans `.claude/commands/` for project-level skills. The directory
`.claude/skills/` has no special meaning to Claude Code — it is just a folder with
a misleading name.

**The fix:**

We created `.claude/commands/` and copied all four skill files into it:

```bash
mkdir .claude/commands
cp .claude/skills/summarize.md  .claude/commands/summarize.md
cp .claude/skills/review.md     .claude/commands/review.md
cp .claude/skills/commit.md     .claude/commands/commit.md
cp .claude/skills/test-runner.md .claude/commands/test-runner.md
```

After this, Claude Code picked up all four skills automatically at session start.

We also updated `README.md` to fix the incorrect path references from `skills/` to
`.claude/commands/` throughout the file.

---

### Step 2 — Testing `/summarize` on `calculator.py`

After the fix, the user ran `/summarize`. Claude:

1. Read `calculator.py` from the demo app
2. Applied the structured prompt from `summarize.md`
3. Returned a formatted report with:
   - Purpose in one sentence
   - A table of all 11 functions (what each does, inputs, returns, side effects)
   - How They Fit Together section
   - Non-Obvious Behavior section (listing all the intentional bugs)
   - One-Line Mental Model sentence

This demonstrated that the skill was now working correctly and producing consistent,
structured output.

---

### Step 3 — Testing `/review` on `calculator.py`

The user ran `/review`. Claude:

1. Used the already-read `calculator.py` content
2. Applied the structured prompt from `review.md`
3. Returned a full structured report:

**Issues found:**

| Category | Count | Examples |
|---|---|---|
| CRASH | 4 | `div`, `average`, `percentage`, `factorial` |
| BUG | 2 | `celsius_to_fahrenheit` (+30 bug), `power` (negative exponents) |
| PERF | 1 | `fibonacci` (no memoization) |
| QUALITY | 3 | `is_even` unnecessary if/else, `average` manual loop, unused loop var |
| STYLE | 1 | No type hints anywhere |

**Overall severity: HIGH**
**Most important fix: `celsius_to_fahrenheit`** — only bug that silently returns wrong
data with no exception, meaning callers can never detect the error.

This demonstrated the `/review` skill working with consistent, prioritized, actionable
output.

---

### Step 4 — The User Asked for This Document

After confirming both skills work, the user asked us to create this tutorial file
(`claude_skill_demo.md`) explaining:
- Everything we did
- How skills work in depth
- The folder structure question (why two folders?)

This is that document.

---

## 9. How Claude Executes a Skill Internally

When you type `/summarize`, here is what happens step by step:

```
1. You press Enter after typing /summarize

2. Claude Code intercepts the message, recognizes the / prefix

3. It looks up "summarize" in its registered skill index
   → Built at session start by scanning ~/.claude/commands/ and .claude/commands/

4. It finds: .claude/commands/summarize.md

5. It reads the file contents:
   → Strips the frontmatter (---description:...---)
   → Takes everything after as the prompt body

6. It builds the full execution context:
   → The skill prompt body
   → Your current open file (the file Claude reads as "the current file")
   → Any selected text in your editor
   → The conversation history so far

7. It sends this combined context to the Claude model as a single prompt

8. Claude processes it and returns the structured response

9. The response is streamed to your chat window
```

The key insight is that **a skill is just a prompt injection**. When you run `/summarize`,
it is identical to typing the full contents of `summarize.md` into the chat manually,
except:
- You type 10 characters instead of 40 lines
- The prompt is always exactly the same (no typos, no drift)
- Your whole team uses the identical prompt

---

## 10. Writing Your Own Skill — Step by Step

Here is how to create a new skill from scratch.

### Step 1 — Identify a repeated task

Ask yourself: "What do I type to Claude over and over?"

Good candidates:
- "Add docstrings to all functions in this file"
- "Write a migration script for this model"
- "Convert this function to be async"
- "Check this SQL query for N+1 problems"

### Step 2 — Create the file

```bash
# For a project-level skill:
touch .claude/commands/my-skill-name.md

# For a global skill (available everywhere):
touch ~/.claude/commands/my-skill-name.md
```

The filename becomes the command name. Use lowercase, hyphens for spaces.

### Step 3 — Write the frontmatter

```markdown
---
description: One sentence. What does this skill do? When should it trigger?
---
```

Make the description specific enough that auto-suggest works correctly.
Bad: `"Helps with code."` — too vague.
Good: `"Add Google-style docstrings to every function in the current file."` — precise.

### Step 4 — Write the prompt body

Structure your prompt with:

```markdown
# What to do
Clear instruction in imperative mood.

# Format your response like this:
[show Claude the exact output structure you want]

# Rules
- Rule 1
- Rule 2
- Edge case: if X happens, do Y
```

The more specific your format instructions, the more consistent the output.
If you want a table, show Claude a table template. If you want code blocks,
say so explicitly.

### Step 5 — Test it

Open a file, type `/my-skill-name`, and see what you get. If the output is wrong:
- Tighten the instructions
- Add a concrete example of what you want
- Break ambiguous rules into explicit steps

### Step 6 — Promote to global (optional)

If the skill is useful outside this project:

```bash
cp .claude/commands/my-skill-name.md ~/.claude/commands/my-skill-name.md
```

Now it works in every project you open.

---

### Example: Writing a `/add-types` Skill from Scratch

```markdown
---
description: Add Python type hints to all function signatures in the current file.
Use when the user wants to type-annotate a file or says "add type hints".
---

Read the current Python file and add type hints to every function signature.

Rules:
1. Add parameter types and return types to every `def` statement
2. Use built-in types where obvious: `int`, `float`, `str`, `bool`, `list`, `dict`
3. Use `Optional[X]` for parameters that can be None
4. If the type is genuinely ambiguous, use `Any` from typing
5. Do NOT change any logic, only the function signatures
6. Do NOT add type hints to variables, only to function parameters and return values

Format: show the complete updated function signature (just the def line), one per
code block, in the order they appear in the file. Then at the end show the
`from typing import ...` line needed at the top of the file.
```

Save this as `.claude/commands/add-types.md` and `/add-types` is immediately available.

---

## 11. Project Folder Structure — Explained

Here is the full, current, correct structure of this project and what each part does:

```
skills_demo/
│
├── README.md
│   The project overview. Explains what skills are and how to use this demo.
│   (Updated in our session to fix the incorrect .claude/skills/ path references)
│
├── claude_skill_demo.md         ← THIS FILE
│   The in-depth tutorial you are reading now.
│
├── .claude/
│   Claude Code's configuration directory for this project.
│   Claude Code automatically reads this directory at session start.
│
│   ├── settings.json
│   │   Project-level Claude Code settings. Currently empty ({}).
│   │   Can be used to configure permissions, tools, model preferences, etc.
│   │
│   ├── commands/                ← THE LIVE SKILL DIRECTORY (what Claude reads)
│   │   These files are registered as slash commands at session start.
│   │   The filename (without .md) = the slash command name.
│   │
│   │   ├── summarize.md         → /summarize
│   │   │   Summarizes a file: functions table, how they fit together,
│   │   │   non-obvious behavior, one-line mental model.
│   │   │
│   │   ├── review.md            → /review
│   │   │   Structured code review: CRASH, BUG, SECURITY, PERF,
│   │   │   QUALITY, STYLE categories with severity rating.
│   │   │
│   │   ├── commit.md            → /commit
│   │   │   Generates a Conventional Commits message from the current git diff.
│   │   │
│   │   └── test-runner.md       → /test-runner
│   │       Generates a pytest file with happy path, edge cases,
│   │       and @pytest.mark.xfail for known bugs.
│   │
│   └── skills/                  ← LEGACY / REDUNDANT (safe to delete)
│       This is the original location where skill files were placed.
│       Claude Code does NOT scan this directory for commands.
│       These files are identical copies of what is in commands/.
│       This folder only exists because it was the original (wrong) location.
│
│       ├── summarize.md         ← duplicate of commands/summarize.md
│       ├── review.md            ← duplicate of commands/review.md
│       ├── commit.md            ← duplicate of commands/commit.md
│       └── test-runner.md       ← duplicate of commands/test-runner.md
│
└── demo_app/
    The practice Python application. Intentionally imperfect code
    designed to give the skills something real and interesting to work on.
    │
    ├── main.py
    │   Entry point. Imports and calls all functions from calculator.py
    │   and utils.py. Contains commented-out crash demonstrations.
    │
    ├── calculator.py
    │   11 math functions. Intentional bugs: ZeroDivisionError in div(),
    │   average(), percentage(). Infinite recursion in factorial(-1).
    │   Silent wrong answer in celsius_to_fahrenheit() (+30 vs +32).
    │   Wrong result for negative exponents in power().
    │
    └── utils.py
        12 string/file utility functions. Intentional bugs:
        no file-existence check in readfile(), unclosed file handle in
        load_json(), 'max' shadows built-in in truncate(), manual loops
        where Python operators would work, and a mystery TIMEOUT = 30
        constant with no explanation.
```

### What to clean up

To put the project in a clean, correct state:

```bash
# Remove the redundant legacy folder
rm -rf .claude/skills/
```

After this, the structure is clean:

```
.claude/
├── settings.json
└── commands/
    ├── summarize.md
    ├── review.md
    ├── commit.md
    └── test-runner.md
```

---

## 12. Quick Reference Cheat Sheet

### Creating a skill

```bash
# Project-level (committed to git, team gets it)
echo "---\ndescription: ...\n---\n\n[prompt here]" > .claude/commands/my-skill.md

# Global (personal, available everywhere)
echo "---\ndescription: ...\n---\n\n[prompt here]" > ~/.claude/commands/my-skill.md
```

### Skill file format

```markdown
---
description: One sentence. What it does. When to auto-trigger.
---

[Your prompt here. Be specific about output format.]
```

### Where Claude looks for skills

| Directory | Scope | Committed to git? |
|---|---|---|
| `~/.claude/commands/` | Global — all projects | No (personal) |
| `.claude/commands/` | Local — this project only | Yes |

### Directories that do NOT work

| Directory | Status |
|---|---|
| `.claude/skills/` | Not scanned — just a folder |
| `skills/` | Not scanned — just a folder |
| `.claude/skills/name/SKILL.md` | Advanced format (not for beginners) |

### The four skills in this project

| Command | What it does | When to use |
|---|---|---|
| `/summarize` | Explains every function in plain English | When you open an unfamiliar file |
| `/review` | Finds bugs, crashes, security issues, style | Before a PR or code handoff |
| `/test-runner` | Generates a full pytest file | When adding test coverage |
| `/commit` | Writes a Conventional Commits message | After making changes |

### The golden rule of skill design

> A good skill does **one thing**, produces **consistent output**, and replaces
> a prompt you would otherwise type **over and over again**.

If your skill does three different things depending on context, split it into three skills.
If the output format varies, add explicit format instructions.
If you only use it once, it does not need to be a skill.

---

*End of tutorial. This document was generated as part of the `skills_demo` project
to explain Claude Code Skills in depth — using the exact skills and debugging session
that took place to build and fix this demo.*
