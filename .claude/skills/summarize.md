---
description: Summarize what a file does — explain every function in plain English, how they relate, and any non-obvious behavior. Use when the user says "explain this", "what does this do", or "walk me through".
---

Read the current file and give me a clear, plain-English summary.

Structure your response like this:

## File: `<filename>`
**Purpose in one sentence:** What is the single responsibility of this file?

---

## Functions

For each function, provide:

| Function | What it does | Inputs | Returns | Side effects |
|---|---|---|---|---|
| `name(args)` | plain English | types | type + description | files, state, exceptions? |

---

## How They Fit Together
Write 2-3 sentences describing how these functions work as a unit.
Which functions depend on which? What is the typical call order?

---

## Non-Obvious Behavior
List any functions that:
- Can raise exceptions (and under what conditions)
- Have bugs or incorrect logic
- Do something surprising that a reader might miss

---

## One-Line Mental Model
Complete this sentence: *"This file is responsible for ________."*
