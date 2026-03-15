---
description: Generate a complete pytest test file for the current Python file. Covers happy path, edge cases, and known bugs marked as xfail. Use when the user wants to write tests or add test coverage.
---

Read the current file and generate a complete pytest test file for it.

Follow these rules:

1. **File naming**: if the source is `calculator.py`, the test file is `test_calculator.py` in the same folder.

2. **One test function per source function** — name them `test_<function_name>_<scenario>`.

3. **Three tiers of tests per function:**
   - `# Happy path` — normal inputs that should work
   - `# Edge cases` — boundary values (0, empty list, None, negative numbers)
   - `# Known bugs` — use `@pytest.mark.xfail(reason="...")` to document bugs that currently exist

4. **Imports** — start with:
   ```python
   import pytest
   from calculator import *   # adjust to match actual filename
   ```

5. **After the test code**, show the terminal command to run the tests:
   ```
   cd demo_app
   pytest test_calculator.py -v
   ```

6. **Briefly explain** any `xfail` test — what bug it is documenting and what the fix would be.
