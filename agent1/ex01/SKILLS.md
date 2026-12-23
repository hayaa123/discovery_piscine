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