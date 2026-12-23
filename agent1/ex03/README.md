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
I would recument the hiring committe to use ATS format since it has labeled fields that can be passed to a structural template, labeled fields with consistent
names are much easier to extract programmatically than a bullet list or a prose sentence.

## First Card
what USER_PROMPT_TEMPLATE does differently from the USER_PROMPT?

User prompt templates give a consistent way to instruct the model and include placeholders for candidate data, making it easy to process many candidates automatically. User prompts, on the other hand, can take any format and require you to manually insert or pass the candidate data for each individual candidate.

## Format Robustness

**Which candidate broke my format:**
Candidate3, it have a missing data that was marked as incomplete.

**How I handled the incomplete profile:**
I have labeled anything missing as Not Provided to avoid any errors that may happen.

**How I adapted for the prose version (plot twist):**
I have added constrains to not add labels or bullet points.