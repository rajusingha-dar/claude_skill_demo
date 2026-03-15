# Skills vs Commands — Complete Guide

> Answers two questions in depth:
> 1. When do you save a skill in `.claude/skills/` vs `.claude/commands/`?
> 2. Do you always invoke skills manually, or can Claude use them automatically?

---

## Table of Contents

1. [The Short Answer](#1-the-short-answer)
2. [The Full History — Why Both Folders Exist](#2-the-full-history--why-both-folders-exist)
3. [Folder Comparison: skills/ vs commands/](#3-folder-comparison-skills-vs-commands)
4. [When to Use Which](#4-when-to-use-which)
5. [The SKILL.md Format — Complete Reference](#5-the-skillmd-format--complete-reference)
6. [Auto-Invocation — Can Claude Use Skills Automatically?](#6-auto-invocation--can-claude-use-skills-automatically)
7. [The Three Invocation Modes](#7-the-three-invocation-modes)
8. [Practical Examples of Each Mode](#8-practical-examples-of-each-mode)
9. [What This Project Should Look Like (Clean State)](#9-what-this-project-should-look-like-clean-state)
10. [Decision Flowchart](#10-decision-flowchart)
11. [Quick Reference Cheat Sheet](#11-quick-reference-cheat-sheet)

---

## 1. The Short Answer

### `.claude/skills/` vs `.claude/commands/`

| | `.claude/commands/name.md` | `.claude/skills/name/SKILL.md` |
|---|---|---|
| **Status** | Legacy (still works) | Modern (recommended) |
| **Format** | Single flat file | Subdirectory + `SKILL.md` |
| **Supporting files** | No | Yes (examples, templates, scripts) |
| **All frontmatter fields** | Yes | Yes |
| **Auto-invocation** | Yes | Yes |

**Use `.claude/skills/`** for new skills going forward. Both work identically for basic
use, but `.claude/skills/` is the modern format and unlocks extra capabilities.

### Manual vs Automatic

**Both.** Skills can be:
- **Invoked manually** by you typing `/skill-name`
- **Invoked automatically** by Claude when your message matches the skill's description
- **Background-only** (hidden from you, Claude-only)

Which behaviour you get is controlled by two frontmatter fields in the skill file.

---

## 2. The Full History — Why Both Folders Exist

Claude Code originally had only one way to define custom commands: flat `.md` files in
`.claude/commands/`. This was simple but limited — one file, no supporting documents,
no directory structure.

```
# Original (legacy) format
.claude/
└── commands/
    └── review.md    → /review
```

Later, the skills system was introduced as a more powerful replacement. Skills live in
`.claude/skills/` and each skill gets its own subdirectory with a required `SKILL.md`
file:

```
# New (recommended) format
.claude/
└── skills/
    └── review/
        ├── SKILL.md          ← required — the skill prompt + frontmatter
        ├── style-guide.md    ← optional — reference Claude can read
        └── examples/         ← optional — example inputs/outputs
```

**The two formats were then unified:** a file at `.claude/commands/review.md` and a
skill at `.claude/skills/review/SKILL.md` both create exactly the same `/review`
command. Your existing `.claude/commands/` files keep working forever.

**If both exist with the same name, `.claude/skills/` takes precedence.**

### What happened in this project

When this project was first created, skill files were placed in `.claude/skills/` as
flat `.md` files (e.g. `.claude/skills/summarize.md`). This was neither the old format
(`.claude/commands/`) nor the new format (`.claude/skills/name/SKILL.md`). It was just
a regular folder with no special meaning to Claude Code.

That is why `/summarize` returned `Unknown skill: summarize` — Claude Code was not
reading that directory at all.

The fix was to copy the files to `.claude/commands/`, which Claude Code does scan.
But the proper modern solution is the `SKILL.md` subdirectory format shown above.

---

## 3. Folder Comparison: skills/ vs commands/

### Feature-by-feature

| Feature | `.claude/commands/name.md` | `.claude/skills/name/SKILL.md` |
|---|---|---|
| Creates `/name` slash command | Yes | Yes |
| `description` frontmatter | Yes | Yes |
| `disable-model-invocation` | Yes | Yes |
| `user-invocable` | Yes | Yes |
| `allowed-tools` | Yes | Yes |
| `model` selection | Yes | Yes |
| `context: fork` (subagent) | Yes | Yes |
| `argument-hint` | Yes | Yes |
| Supporting files in same directory | No | Yes |
| Nested subdirectories | No | Yes |
| Reference documents bundled with skill | No | Yes |

### What "supporting files" means in practice

With `.claude/skills/`, your skill can include extra files Claude reads as context:

```
.claude/skills/review/
├── SKILL.md                 ← the skill prompt
├── our-style-guide.md       ← Claude reads this during review
├── example-good-review.md   ← shows Claude what ideal output looks like
└── scripts/
    └── lint-check.sh        ← script the skill can run
```

Inside `SKILL.md`, you reference these with relative links:

```markdown
Before reviewing, read [our-style-guide.md](our-style-guide.md) so you
know the team's conventions. For what a good review looks like, see
[example-good-review.md](example-good-review.md).
```

Claude loads the referenced files automatically when the skill runs. This is not
possible with the flat `.claude/commands/` format.

---

## 4. When to Use Which

### Use `.claude/commands/name.md` when:
- You are maintaining an existing project that already uses this format
- The skill is simple — just a prompt, no supporting documents needed
- You want maximum compatibility and simplicity

### Use `.claude/skills/name/SKILL.md` when:
- You are creating a new skill (this is the recommended default)
- The skill needs supporting reference documents (style guides, examples, templates)
- You want to bundle scripts the skill can execute
- You want to use `context: fork` to run the skill in an isolated subagent

### Rule of thumb

> For anything new, always use `.claude/skills/name/SKILL.md`.
> For existing `.claude/commands/` files, you do not need to migrate them — they work fine.

---

## 5. The SKILL.md Format — Complete Reference

A `SKILL.md` file has two parts: a YAML frontmatter block, and the prompt body.

```markdown
---
name: my-skill
description: What this skill does. When Claude should use it automatically.
disable-model-invocation: false
user-invocable: true
allowed-tools: Read, Grep, Glob
model: sonnet
context: fork
agent: Explore
argument-hint: [filename]
---

[Your prompt here. This is what Claude executes when the skill is invoked.]
```

### All frontmatter fields

| Field | Type | Default | What it controls |
|---|---|---|---|
| `name` | string | (directory name) | The slash command name. Must be lowercase, hyphens allowed. |
| `description` | string | — | **Most important field.** What the skill does. Claude reads this to decide when to auto-invoke. |
| `disable-model-invocation` | boolean | `false` | `true` = Claude can NEVER auto-invoke; only you can type `/name` |
| `user-invocable` | boolean | `true` | `false` = Claude CAN auto-invoke but you CANNOT type `/name` |
| `allowed-tools` | string | (all) | Comma-separated list of tools this skill is allowed to use |
| `model` | string | (current) | Which Claude model to use: `sonnet`, `opus`, `haiku`, or a full model ID |
| `context` | string | (inline) | `fork` = run in isolated subagent instead of main conversation |
| `agent` | string | `general-purpose` | Which subagent type when `context: fork` is set |
| `argument-hint` | string | — | Hint shown in autocomplete, e.g. `[issue-number]` |

### String substitutions in the prompt body

Inside the prompt body, you can use variables that get replaced at runtime:

| Variable | Replaced with |
|---|---|
| `$ARGUMENTS` | Everything the user typed after `/skill-name` |
| `$0`, `$1`, `$2` | Individual arguments (space-separated) |
| `${CLAUDE_SESSION_ID}` | The current session ID |
| `${CLAUDE_SKILL_DIR}` | The directory containing this SKILL.md |

**Example using arguments:**

```markdown
---
name: fix-issue
description: Fix a specific GitHub issue number
argument-hint: [issue-number]
---

Look up GitHub issue number $ARGUMENTS.
Read the related code files and fix the bug described in the issue.
Write a brief explanation of what you changed and why.
```

Invoked as: `/fix-issue 142` → `$ARGUMENTS` becomes `142`.

---

## 6. Auto-Invocation — Can Claude Use Skills Automatically?

**Yes.** This is one of the most important and least-understood features of skills.

Claude Code always loads the **descriptions** of all your skills into its context at
session start. This means Claude knows what skills exist and what they are for, even
before you type anything.

When you send a message, Claude checks whether your request matches any skill's
description. If it does, Claude can load the full skill and execute it — **without
you typing the slash command**.

### How it works step by step

```
1. Session starts
   → Claude loads ALL skill descriptions into context
   → Full skill content is NOT loaded yet (just descriptions)

2. You type: "can you explain what this file does?"

3. Claude checks descriptions:
   → /summarize: "Summarize what a file does — explain every function in
     plain English. Use when the user says 'explain this', 'what does this do'."
   → This matches! Claude loads the full summarize.md content.

4. Claude executes the skill prompt against your current file
   → You get the structured summary output

5. You never typed /summarize
```

### The description field is the trigger

The `description` you write in your frontmatter is not just documentation — it is the
**pattern Claude uses to decide when to auto-invoke your skill**. Write it carefully.

**Weak description (vague, poor auto-trigger):**
```yaml
description: Helps with code.
```

**Strong description (specific, reliable auto-trigger):**
```yaml
description: Summarize what a file does — explain every function in plain
English, how they relate, and any non-obvious behavior. Use when the user
says "explain this", "what does this do", or "walk me through".
```

---

## 7. The Three Invocation Modes

You control how a skill can be invoked using two frontmatter fields:
`disable-model-invocation` and `user-invocable`.

### Mode 1 — Both (default)

```yaml
---
description: ...
# (no disable-model-invocation or user-invocable fields)
---
```

| You can type `/name` | Claude can auto-invoke | Description in context |
|---|---|---|
| Yes | Yes | Always loaded |

**Use for:** General-purpose skills like `/summarize`, `/review` that are useful both
ways. You can call them explicitly, but Claude can also suggest them automatically.

---

### Mode 2 — Manual only (disable auto-invoke)

```yaml
---
description: ...
disable-model-invocation: true
---
```

| You can type `/name` | Claude can auto-invoke | Description in context |
|---|---|---|
| Yes | **No** | Not loaded |

**Use for:** Skills that should NEVER run automatically because they have side effects
— deploying to production, sending messages, deleting data, writing files.

**Real examples:**
```yaml
---
name: deploy
description: Deploy the application to production
disable-model-invocation: true   ← Claude will NEVER run this on its own
---
```

```yaml
---
name: commit
description: Generate a commit message and create the git commit
disable-model-invocation: true   ← You decide when to commit, not Claude
---
```

---

### Mode 3 — Claude only (background/hidden)

```yaml
---
description: ...
user-invocable: false
---
```

| You can type `/name` | Claude can auto-invoke | Description in context |
|---|---|---|
| **No** | Yes | Always loaded |

**Use for:** Skills that are reference material or background knowledge — things Claude
should absorb and use silently without you ever calling them.

**Real examples:**
```yaml
---
name: our-code-style
description: Our team's coding conventions. Load when writing or reviewing code.
user-invocable: false   ← hidden from /menu, Claude loads it automatically
---

We always use snake_case. No magic numbers. All public functions need docstrings.
Maximum line length is 88 characters (Black formatter default). ...
```

```yaml
---
name: project-context
description: Background context about this project. Load at session start.
user-invocable: false
---

This is a payment processing system. PCI-DSS compliance is required.
Never log card numbers. The `payments/` module is the most critical path...
```

---

### Summary table

| Scenario | `disable-model-invocation` | `user-invocable` |
|---|---|---|
| Normal skill — both can use | (omit both) | (omit both) |
| Dangerous/side-effect — manual only | `true` | (omit) |
| Reference/background — auto-only | (omit) | `false` |
| Completely locked — no one invokes | `true` | `false` |

---

## 8. Practical Examples of Each Mode

### Example A — `/review` (default mode, both can invoke)

```markdown
---
name: review
description: Perform a structured code review. Find bugs, crashes, security issues,
and style violations. Use when the user asks to review, check, or find issues in code.
---

Review the current file and give a structured report with CRASH, BUG, SECURITY,
PERF, QUALITY, STYLE categories...
```

**Behaviour:**
- You type `/review` → runs
- You say "can you check this file for bugs?" → Claude auto-invokes it
- Both work

---

### Example B — `/deploy` (manual only, disable auto-invoke)

```markdown
---
name: deploy
description: Deploy the current branch to the production environment.
disable-model-invocation: true
---

1. Run the full test suite first: `pytest tests/ -v`
2. If all tests pass, run: `./scripts/deploy.sh production`
3. Monitor the deployment logs for 2 minutes
4. Report success or failure
```

**Behaviour:**
- You type `/deploy` → runs
- You say "let's deploy this" → Claude does NOT auto-invoke it (by design)
- You are always in control of production deployments

---

### Example C — `our-conventions` (auto-only, hidden)

```markdown
---
name: our-conventions
description: Team coding conventions. Load silently when writing or reviewing
any code in this project.
user-invocable: false
---

This project follows these rules:
- All functions must have type hints
- Use `pathlib.Path` not `os.path`
- Never use bare `except:` — always catch specific exceptions
- SQL queries must use parameterized inputs (no f-strings in SQL)
- All API responses must be validated with Pydantic models
```

**Behaviour:**
- `/our-conventions` → does not exist in the menu, cannot be typed
- You write any code → Claude silently knows these conventions and applies them
- Acts like a persistent background instruction that is always active

---

## 9. What This Project Should Look Like (Clean State)

Currently this project has three locations with skill files. Here is what each one is,
whether it is needed, and what the clean final state should be.

### Current state (messy)

```
.claude/
├── settings.json
├── skills/                     ← WRONG LOCATION — flat .md files here don't work
│   ├── summarize.md            ← duplicate, not read by Claude Code
│   ├── review.md               ← duplicate, not read by Claude Code
│   ├── commit.md               ← duplicate, not read by Claude Code
│   └── test-runner.md          ← duplicate, not read by Claude Code
└── commands/                   ← LEGACY FORMAT — works but outdated
    ├── summarize.md            ← active, this is why /summarize works now
    ├── review.md               ← active
    ├── commit.md               ← active
    └── test-runner.md          ← active
```

### Clean modern state (recommended)

Delete `.claude/skills/` (the broken flat files) and `.claude/commands/` (legacy),
and migrate to the proper `SKILL.md` subdirectory format:

```
.claude/
├── settings.json
└── skills/
    ├── summarize/
    │   └── SKILL.md            → /summarize
    ├── review/
    │   └── SKILL.md            → /review
    ├── commit/
    │   └── SKILL.md            → /commit (with disable-model-invocation: true)
    └── test-runner/
        └── SKILL.md            → /test-runner
```

**Migration steps:**

```bash
# 1. Create the new subdirectory structure
mkdir -p .claude/skills/summarize
mkdir -p .claude/skills/review
mkdir -p .claude/skills/commit
mkdir -p .claude/skills/test-runner

# 2. Copy each file and rename to SKILL.md
cp .claude/commands/summarize.md   .claude/skills/summarize/SKILL.md
cp .claude/commands/review.md      .claude/skills/review/SKILL.md
cp .claude/commands/commit.md      .claude/skills/commit/SKILL.md
cp .claude/commands/test-runner.md .claude/skills/test-runner/SKILL.md

# 3. Delete the old locations
rm -rf .claude/commands/
# (the .claude/skills/*.md flat files were already non-functional, also delete)
rm .claude/skills/*.md 2>/dev/null || true
```

**Note for this demo project:** The current `.claude/commands/` setup works correctly
and is sufficient for learning purposes. Migration to `SKILL.md` format is recommended
for production projects or when you need the extra features (supporting files, subagent
execution, etc.).

---

## 10. Decision Flowchart

```
Are you creating a new skill?
│
├── YES
│   │
│   └── Does it need supporting files (style guides, examples, scripts)?
│       │
│       ├── YES → Use .claude/skills/name/SKILL.md
│       │
│       └── NO  → Either works. Prefer .claude/skills/name/SKILL.md (modern standard)
│
└── NO (maintaining existing skill)
    │
    └── Is it in .claude/commands/?
        │
        ├── YES → Leave it. It works. No need to migrate.
        │
        └── NO (it's a flat file in .claude/skills/)
            └── It doesn't work. Move it to .claude/commands/ or .claude/skills/name/SKILL.md


Should Claude auto-invoke this skill?
│
├── YES (you want Claude to use it automatically when relevant)
│   │
│   └── Should users also be able to type /name manually?
│       │
│       ├── YES → Default (no special fields needed)
│       └── NO  → Add: user-invocable: false
│
└── NO (only you should invoke it — side effects, deployments, destructive ops)
    │
    └── Add: disable-model-invocation: true
```

---

## 11. Quick Reference Cheat Sheet

### Folder locations

```
~/.claude/commands/name.md           Global, legacy format
~/.claude/skills/name/SKILL.md       Global, modern format (recommended)

.claude/commands/name.md             Project-level, legacy format
.claude/skills/name/SKILL.md         Project-level, modern format (recommended)
```

### Minimal skill file

```markdown
---
description: What this does. When to use it.
---

[Your instructions here]
```

### Skill with all key fields

```markdown
---
name: my-skill
description: What it does and when Claude should auto-invoke it.
disable-model-invocation: false
user-invocable: true
allowed-tools: Read, Grep, Glob
model: sonnet
argument-hint: [filename]
---

Do something with $ARGUMENTS in the current file.
```

### Invocation control summary

| You want... | Use this |
|---|---|
| Both manual `/name` AND auto-invoke | (default — no fields needed) |
| Manual `/name` ONLY — never auto | `disable-model-invocation: true` |
| Auto-invoke ONLY — hidden from `/` menu | `user-invocable: false` |
| Neither (completely locked) | Both fields set |

### The golden rule

> `.claude/skills/` is for the **new SKILL.md subdirectory format**.
> `.claude/commands/` is for the **legacy flat-file format**.
> A flat `.md` file directly inside `.claude/skills/` (not in a subdirectory) does
> **nothing** — it is not read by Claude Code.

---

*This file is part of the `claude_skill_demo` project.*
*See also: [README.md](README.md) and [claude_skill_demo.md](claude_skill_demo.md)*
