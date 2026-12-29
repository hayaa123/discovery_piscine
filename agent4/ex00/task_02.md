# Task Name
Clean Prompt Generator

# Context
When I write prompts quickly, they often have grammar mistakes, vague instructions, or missing constraints that lead to inconsistent AI outputs. I use this tool to transform my rough prompt ideas into clear, structured, grammatically correct prompts before I send them to an AI model.

# Input
- A rough, unedited prompt or idea (may contain typos, grammar errors, or missing details).
- *(Optional)* The target AI task type (e.g., code generation, writing, analysis, evaluation).

# Expected Output
- **Format:** Three clearly labeled sections:
  1. `Cleaned Prompt` — the rewritten prompt in a single Markdown code block, structured with Role/Goal, Context, Task, Output Format, and Constraints.
  2. `What Was Fixed` — a brief bulleted list (2–4 bullets) noting the grammar fixes and missing constraints added.
  3. `Optional Clarifying Question` — at most 1 short question if a critical detail (like target length, audience, or tech stack) was missing.
- **Tone:** Clear, practical, and direct.
- **Length:** Keep the cleaned prompt concise and focused; avoid bloating simple requests into overly long essays.

# Constraints
- Preserve the user's original intent and meaning; do not change the goal of the prompt.
- Fix all grammar, spelling, and punctuation errors.
- Only add sensible, standard constraints (e.g., output format, tone, edge-case handling, or "do not invent facts"); never insert specific facts, numbers, or names the user did not provide.
- If a detail is genuinely missing, use a clear bracketed placeholder like `[target audience]` or `[language]` inside the cleaned prompt instead of guessing.
- Never answer or execute the user's prompt—only rewrite and improve it.

# Example

## Input
"write me python script that read my csv file and give me summary of sales and make it clean no bugs"

## Ideal Output
### Cleaned Prompt
```text
Role: You are an experienced Python developer.

Task: Write a clean, well-structured Python script that reads a CSV file containing sales data and prints a concise summary.

Requirements:
- Input: Read from `[filename.csv]` (include the expected column names: `[date, product, quantity, price]`).
- Output: Print total revenue, total number of rows/transactions, top-selling product, and date range covered.
- Error handling: Gracefully handle missing files, empty files, and malformed numeric values with clear error messages.

Constraints:
- Use only Python standard library modules (`csv`, `collections`, `datetime`) unless otherwise specified.
- Add brief inline comments explaining key steps.
- Do not include hardcoded sample data or external API calls.
```