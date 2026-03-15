# Claude Code Skills - Learning Demo

## What Are Skills?

Skills are **custom slash commands** you create for Claude Code. They are markdown files
that contain a prompt/instruction, and you invoke them with `/skill-name` in your chat.

Think of skills like **macros or shortcuts** — instead of typing a long, repeated instruction
every time, you write it once as a skill and reuse it with a simple command.

**Example:**
- Instead of typing: *"Review this code for bugs, style issues, and security problems. Give me a structured report."*
- You just type: `/review`

---

## Where Do Skills Live?

Skills are markdown (`.md`) files stored in one of two locations:

| Location | Scope |
|---|---|
| `~/.claude/commands/` | Global — available in ALL your projects |
| `.claude/commands/` | Local — available only in THIS project |

Claude Code automatically discovers and registers any `.md` file in these folders as a skill.

---

## Why Do We Need Skills?

| Problem Without Skills | Solution With Skills |
|---|---|
| Typing the same long prompt repeatedly | Define it once, call it with `/name` |
| Team members using different review standards | Share a `/review` skill in the repo |
| Forgetting the exact wording of a complex prompt | It's saved and versioned in a file |
| Context lost between sessions | Skills persist across all sessions |

**Key benefits:**
- **Consistency** — same prompt, every time, no typos or drift
- **Shareability** — commit skills to git so the whole team uses them
- **Speed** — one short command replaces paragraphs of instructions
- **Composability** — skills can reference other skills or be chained

---

## How Do Skills Work? (Trigger Logic)

Each skill file can optionally define:
- **A trigger description** — tells Claude WHEN to auto-suggest the skill
- **The prompt body** — what Claude does when you invoke it

When you type `/skill-name`, Claude reads the skill file and executes the prompt
against your current context (selected code, open file, conversation history, etc.).

---

## Project Structure

```
skills_demo/
│
├── README.md                        ← You are here (project explanation)
│
├── .claude/
│   ├── settings.json                ← Claude Code project settings
│   └── commands/                    ← LOCAL skills for this demo project
│       ├── commit.md                ← Skill: auto-generate a git commit message
│       ├── review.md                ← Skill: code review with structured output
│       ├── test-runner.md           ← Skill: run tests and summarize results
│       └── summarize.md             ← Skill: summarize what a file/function does
│
└── demo_app/                        ← A small Python app to practice skills ON
    ├── main.py                      ← Entry point
    ├── calculator.py                ← Some business logic (intentionally imperfect)
    └── utils.py                     ← Helper utilities
```

---

## What We Are Trying to Achieve

This project is a **hands-on learning environment** for Claude Code Skills. Here is the
learning journey:

### Step 1 — Understand the Concept
Read this file. Understand that skills = reusable slash commands backed by markdown files.

### Step 2 — Read the Skills
Open each file in the `skills/` folder. Each one is a self-contained prompt with comments
explaining what it does and why it is written that way.

### Step 3 — Try the Skills on the Demo App
The `demo_app/` folder contains a small Python app with intentional issues — messy code,
missing tests, no docstrings. Use the skills to:
- `/review` — find the issues
- `/summarize` — understand what each file does
- `/test-runner` — generate and run tests
- `/commit` — write a commit message after making a fix

### Step 4 — Write Your Own Skill
After experiencing built-in skills, write a new `.md` file in the `.claude/commands/` folder.
Design a skill that solves a repetitive problem YOU have in your workflow.

### Step 5 — Promote to Global
If a skill is useful beyond this project, copy it to `~/.claude/commands/` so it is
available everywhere.

---

## Key Concepts Summary

```
Skill = a .md file with a prompt inside
Invocation = typing /skill-name in Claude Code chat
Scope = local (.claude/skills/) or global (~/.claude/skills/)
Trigger = optional metadata telling Claude when to auto-suggest a skill
Context = skills operate on your current file, selection, or conversation
```

---

## What Makes a Good Skill?

- **Specific** — does one thing well, not ten things poorly
- **Reusable** — generic enough to work across files/projects
- **Clear** — the prompt is unambiguous so Claude gives consistent output
- **Named well** — the filename IS the command, so `/fix-types` is better than `/do-stuff`
