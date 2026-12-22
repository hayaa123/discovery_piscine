# SKILLS.md — HR Recruiter

## System Prompt Observations

**Test A result (everything in one message):**
```
**Candidate Profile: Alice Martin**

* **Experience:** 5 years in Marketing
* **Core Skills:** SEO, Copywriting, Project Management

**Recruiter Summary:**
Alice Martin is an experienced marketing professional with a 5-year background in the field. She offers a well-rounded blend of creative, technical, and organizational capabilities—combining content creation and search optimization (copywriting and SEO) with the ability to oversee and deliver initiatives (project management). Based on her experience level and skill set, she is well-suited for mid-level roles such as Marketing Manager, Content Strategist, or Campaign Coordinator.
```

**Test B result (with system prompt):**
Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management.

## Chosen Approach

**Why the system prompt approach is more reliable:**

Because the model is trained to treat the system prompt as higher-priority authority, the core rules (like tone, format, or boundaries) stay cleanly separated from the messy, changing details of each request—making the AI far more consistent, predictable, and less likely to get confused or forget how it’s supposed to behave as the conversation goes on.

---

## Format Tests

**Format A — Labeled fields:**
System prompt used:
```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

Result:
```
PROFILE: Sophie Bernard is a Business Administration graduate with three years of experience working as a customer support manager.
STRENGTHS: She combines people management experience with core support competencies, including conflict resolution, CRM tool proficiency, and fluent English.
WATCH OUT: Her profile lacks quantifiable performance metrics to demonstrate the impact of her management experience.
```

**Format B — Bullet list:**
System prompt used:
```
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

Result:
```
* Sophie Bernard presents a strong profile for a mid-level customer service leadership role based on her three years of management experience.
* Her Bachelor in Business Administration provides a solid educational foundation for understanding broader operational and business goals.
* Her expertise in conflict resolution and CRM tools directly aligns with the core technical and soft skills required in support management.
* Fluent English proficiency makes her a viable candidate for handling international clients or leading multilingual teams.
* During the initial screening, we should verify the specific CRM platforms she has mastered and the size of the teams she previously supervised.
* We should also ask for concrete metrics demonstrating how she improved KPIs such as CSAT, resolution time, or retention in her previous role.
```

**Format C — One-line verdict:**
System prompt used:
```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```

Result:
```
SHORTLIST: Sophie brings three years of relevant customer support management experience, a Bachelor's degree in Business Administration, and essential skills in conflict resolution, CRM tools, and fluent English.
```

**My recommendation to the hiring committee:**
I would recument the hiring committe to use ATS format since it hase labeled fields that can be passed to a structural template, labeled fields with consistent
names are much easier to extract programmatically than a bullet list or a prose sentence.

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

## Format Robustness

**Which candidate broke my format:**
Candidate3

**How I handled the incomplete profile:**


**How I adapted for the prose version (plot twist):**
(describe the change in your system prompt)

**3 rules for writing a robust system prompt:**
1. (rule one)
2. (rule two)
3. (rule three)