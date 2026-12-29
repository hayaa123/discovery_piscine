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

## Tool 01 
prompts I used to generate the task_01.md

1. **Initial `tool_01.py` generation prompt:**
> "now lets go to ex01
> generate me a python script that will converts our task_01.md file into a tool. note that the .env file will be on the root directory and that I am using a grok API and gpt-oss model. the tool musty follow the instruction of the task_01.md.
> I have took the same content that you generated."


2. **Format constraint for code output:**
> "this file did not require any downloads
> `[pasted outreach.py template]`
> generate the code inside a code block do not use a file generation tool"


3. **Move input from terminal to a web interface:**
> "dealing with my tool in terminal is not convenient, make the tool more user friendly by making all the inputs from the webpage and check if this is ok in the subject that I provided to you, remember we are at ex01"


4. **Request to generate the `.py` file directly:**
> "I mean generate the .py file"


5. **Add file upload support to the web UI:**
> "can we make this more dinamic like uploading the files and read it content? or this is too much for the ex01"


6. **Add GitHub URL fetching to check the repository:**
> "ok lets make one extra challange that I give the githup url for the model to check my solution"


7. **Add PDF evaluation sheet support and restrict submission input to a GitHub repository URL:**
> "make the code support pdf for the evaluation sheet and remove the manual adition of files for the submission only a githup repo will be submitted"


8. **Fix PDF text extraction failure (`Module5 eval.pdf`):**
> "No readable text could be extracted from 'Module5 eval.pdf'. If it is a scanned/image PDF, paste the evaluation criteria text manually."

9. **for now remove the pdf support only the copy text block will be the evaluation sheet content.**

The number of iteration is 9 all of them is demonistrated above.

**What Had to Be Fixed / Adjusted**
1. **Dependency & output format alignment:** Adjusted the first script from third-party groq/dotenv imports to Python standard-library modules (urllib.request, json, os, sys) and ensured the code was delivered directly in a Markdown code block.

2. **Terminal friction:** Replaced input() loops with an HTTP server and HTML form on 127.0.0.1:8080 so criteria and submission inputs could be entered in the browser while still writing results to dashboard/index.html between the required HTML comment markers.

3. **Submission workflow scope:** Added file uploads and GitHub URL retrieval to inspect submitted work dynamically, then removed manual submission file/text inputs so submissions come strictly from a GitHub URL.

4. **PDF extraction limitation & scope cleanup:** Added standard-library PDF stream parsing (zlib + regex) for evaluation sheets, hit a failure extracting text from Module5 eval.pdf (indicating compressed/hex/image-based PDF encoding), and ultimately stripped out PDF and file-upload handling to keep the evaluation sheet input as a plain text block.

The number of iteration is 9 all of them is demonistrated above.

**Why is this useful?**

It lets me verify my 42 Amman submissions directly from a GitHub repository URL against pasted evaluation criteria in a browser form without tedious terminal input or manual file copying. It also catches missing files, path mismatches, or broken constraints before peer evaluation while enforcing a strict rubric-driven checklist without inventing extra rules.