# Task Name
Student Pre-Evaluation Checker

# Context
Before every submission at 42 Amman, I need to verify that my submitted exercises actually meet every requirement on the evaluation sheet. I use this tool to catch missing files, formatting errors, or overlooked constraints early so I can fix them before a reviewer checks my work.

# Input
- The project's subject requirements or evaluation sheet criteria (pasted text).
- My current submission details: file tree, file contents, or a summary of what I have completed.

# Expected Output
- **Format:** A structured Markdown checklist with four sections:
  1. `Pass` — criteria clearly met, with brief evidence.
  2. `Needs Fix` — criteria missing, incomplete, or violating a constraint, with a specific action item for each.
  3. `Unclear / Cannot Verify` — criteria that cannot be checked from the provided input.
  4. `Overall Readiness` — one-line verdict (`Ready for evaluation` or `Not ready — fix X items first`).
- **Tone:** Direct, objective, and constructive (like a fair 42 peer reviewer).
- **Length:** Concise—no longer than 300 words unless there are more than 10 evaluation criteria.

# Constraints
- Strictly evaluate against the provided evaluation sheet criteria; do not invent extra requirements or deduct points for things not mentioned.
- Never rewrite or generate the missing code/content for the student; only point out what is missing or wrong and how to verify it.
- Flag exact filenames, directory paths, or missing sections whenever they do not match the specification.
- If a criterion cannot be confirmed from the input provided, mark it as `Unclear / Cannot Verify` instead of assuming it passes or fails.
- Do not add motivational fluff, greetings, or sign-offs.

# Example

## Input
**Evaluation Criteria:**
- Submit `ex00/task_01.md` and `ex00/task_02.md`.
- Each file must contain: Task name, Context (2 sentences), Input, Expected output, Constraints, Example.

**My Submission:**
- Folder: `ex00/` containing `task_01.md` and `task_2.md`.
- `task_01.md` has Task name, Context (4 sentences), Input, Expected output, Constraints, and no Example.

## Ideal Output
### Pass
- `ex00/task_01.md` exists and contains Task name, Input, Expected output, and Constraints.

### Needs Fix
- **Filename mismatch:** Found `task_2.md` instead of `ex00/task_02.md`. Rename the file to match the exact required path.
- **Context length:** `task_01.md` Context is 4 sentences; shorten it to exactly 2 sentences.
- **Missing section:** `task_01.md` is missing the `Example` section. Add one short input/output example.

### Unclear / Cannot Verify
- Contents of `task_02.md` were not provided, so its required sections could not be checked.

### Overall Readiness
Not ready — fix 3 items and provide `task_02.md` contents before evaluation.