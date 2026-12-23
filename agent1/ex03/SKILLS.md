# SKILLS.md — HR Recruiter

## Chosen Approach

**Why the system prompt approach is more reliable:**

Because the model is trained to treat the system prompt as higher-priority authority, the core rules (like tone, format, or boundaries) stay cleanly separated from the messy, changing details of each request—making the AI far more consistent, predictable, and less likely to get confused or forget how it’s supposed to behave as the conversation goes on.

---

## Chosen Format

**Format A — Labeled fields:**
System prompt used:
```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

This format has been chosen because it has labeled fields that can be passed to a structural template, labeled fields with consistent names are much easier to extract programmatically than a bullet list or a prose sentence.

---

## First Card

**System prompt used in profile.py:**
```
You are an HR recruiter. Always respond with a clean profile card.
The card must show:
- The candidate name and current or last role.
- A skill summary in bullet points, 3 items maximum.
- A one-sentence recruiter verdict.
```

**User prompt template used in profile.py:**
```
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

**What would happen without the system prompt:**
The model will generate a summary with a random format that does not fit the card structure.

---

## Robustness Rules

**3 rules for writing a robust system prompt:**

1. Context: Tells the model who it is, what world or data it is operating in, and any background assumptions. Without context, the model guesses defaults.

2. Goal: Defines what success looks like—the primary task, objective, or desired outcome. Clear goals keep the model focused instead of wandering or over-explaining.

3. Constraints and Output Format: Sets clear boundaries—what not to do, tone limits, edge-case behavior, and the required structure (e.g., JSON, bullets, concise summary). These guardrails prevent drift, hallucinations, and inconsistent formatting.