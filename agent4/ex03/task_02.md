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

## Tool 02

The exact prompt I used to generate tool_02.py:

"""

now I reached to ex02
I have the following task_02.md 
```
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

now I want you to generate a tool that uses grok api and .env key in my root repository with the name GROQ_API_KEY, I am using gpt-oss modle.
The website you will generate should have a text box to past my prompt in and a submit button to pass the prompt to the model. the model should behave based on its task_02.md file instructions meaning the output should be as mentioned.

"""

**How this prompt differed from the one I wrote in Exercise 01 and why — what did I improve?**

In Exercise 01, I started with a basic prompt and added details step by step as I tested it—changing from CLI to a web form, adding GitHub URL support, and tightening the rules one round at a time.

In this prompt, I gave everything up front in one message: the exact goal, the features I wanted, and the rules to follow. Because nothing was left for the AI to guess, it generated the right code on the first try.

In short, I moved from discovering requirements through trial and error to planning and specifying them before generating.

**how this tool complements the first one in my daily life:**

The Clean Prompt Generator helps me write clear, constraint-filled prompts from the start so I spend less time fixing mistakes, while the Pre-Evaluation Checker checks my finished work against the evaluation sheet before peer evaluation. Together, they cover writing and checking my tasks with fewer rewrites.

 ## Dashboard

1. **Initial Dashboard Generation Prompt:**

> "I have provided you with tas_01.md, task_02.md, tool_01.py, tool_02.py and the subject.
> generate a complete
> dashboard/index.html with its own style.css .
> it must show:
> My name (haya) and a one-sentence tagline describing what your toolkit does for me.
> A SKILLS.md collection: all the files you built this week (journalist, HR, communications, sales, and
> my two personal ones the tash_01.md and task_02.md), each with a one-line description.
> Two tool cards: one per tool, each with its name, a short description, and a placeholder for the output.
> I want the color to be suitable for an adult girls , use bink but make it feel like a grown up. make the style trendy and bright without loosing the adult and minimalist factors."

2. **Marker Injection & Tool Connection Prompt:**

> "now edit the tool_01.py and tool_02.py so they nject their output using HTML comment markers. When asking your AI to generate the new
> dashboard HTML, tell it: “In the Tool 01 card, add the lines <!– TOOL_01_OUTPUT_START –> and <!–
> TOOL_01_OUTPUT_END –> where the output should appear. Do the same in the Tool 02 card with
> TOOL_02_OUTPUT_START and TOOL_02_OUTPUT_END .” Without these markers your tools cannot find
> where to write their output.
> when I call any one of the files its open its own local server and render its content only and override the existing html"

3. **Dashboard as Single Visual Source Prompt:**

> "great now edit the tools so they dont generate thier own html templates when running so the dashboard.html is the only source of visuals"

4. **Inline Inputs & Processing Inside `index.html` Prompt:**

> "The subject says that the conent of the tool should be injected inside the index.html, so I expect the text boxes and processing to happen inside."

--------

**final reflection**

This week I built four role-based SKILLS.md specifications across journalism, HR, communications, and sales, followed by two personal agent tools—a Student Pre-Evaluation Checker (task_01.md and tool_01.py) and a Clean Prompt Generator (task_02.md and tool_02.py)—wired into a single dashboard/index.html interface. What surprised me most was how closely writing a disciplined specification mirrored engineering reliable software, since vague instructions or trial-and-error prompting caused friction while clear up-front constraints produced cleaner results. I also realized that combining a system prompt specification, external context or inputs, and code that calls a model and acts on the output is what makes a system an agent rather than just a basic text reply. Going forward, I plan to use tool_02.py to sharpen rough prompts before I send them and tool_01.py to audit my 42 Amman submissions against evaluation criteria before peer evaluation. Whenever I face a recurring, repetitive task in my studies or projects, I can follow this same pattern by writing a SKILLS.md first and letting an agent handle the routine execution.