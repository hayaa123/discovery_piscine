## Persona Combination Tests
Test A — HR style only Result:
```
PROFILE: We are looking for a full-time, remote-friendly Junior Web Developer to join our 4-person product team, working primarily with HTML, CSS, and basic JavaScript, with React and Figma experience as a plus.
STRENGTHS: The position offers flexible remote work and close collaboration in a small, focused product team where core front-end fundamentals are valued alongside opportunities to use modern tools.
WATCH OUT: Essential job posting details such as compensation, daily responsibilities, company overview, and application instructions are missing from the provided requirements.
```

Test B — Journalist style only Result:
```
**Job Title:** Junior Web Developer  
**Team:** Product Team (4 people)  
**Contract:** Full-time (Remote possible)  
**Location:** [Location / Remote]

---

### About the Role
Meaningful digital products are built through steady iteration, clean foundations, and practical problem-solving. We are looking for a **Junior Web Developer** to join our close-knit, four-person Product Team. 

In a small team, your work has an immediate, visible impact. Rather than getting lost in layers of bureaucracy, you will work directly alongside product builders to turn ideas into reliable, user-friendly interfaces. This is an ideal role for someone early in their career who values clarity, enjoys solving everyday technical puzzles, and wants to grow steadily in a supportive environment.

### What You’ll Do
* **Build clean, responsive interfaces:** Translate layouts and requirements into structured, accessible web pages using HTML and CSS.
* **Add practical interactivity:** Use JavaScript to implement straightforward features, improve user flows, and resolve front-end bugs.
* **Collaborate closely:** Work daily with our 4-person product team to test, refine, and ship steady improvements to our platform.
* **Learn and adapt:** Grow your technical toolkit alongside experienced teammates through regular code reviews and hands-on problem solving.

### What You Bring (Required)
* A solid grasp of **HTML** and **CSS** (including responsive layout principles).
* Familiarity with **basic JavaScript** and how it interacts with the DOM.
* An eye for detail and a commitment to writing clean, readable code.
* A constructive, solution-oriented mindset—you view bugs and roadblocks as practical challenges to work through rather than setbacks.

### Nice to Have
* Familiarity with **React** (or a strong interest in learning component-based development).
* Experience using **Figma** to inspect designs, export assets, or collaborate on UI layouts.

### How We Work
* **Focused & Collaborative:** As part of a 4-person product team, communication is direct, transparent, and purposeful.
* **Flexible Setup:** This is a **full-time** position with **remote work available**, allowing you to structure your environment for focused, productive work.
* **Room to Grow:** You don't need to know everything on day one. We care most about strong fundamentals, curiosity, and steady progress.

---

### How to Apply
If you are ready to build practical, lasting web experiences with a small and dedicated team, we would love to hear from you. 

Please send your **CV/resume** along with a link to your **GitHub, portfolio, or a couple of projects you’ve built** to **[email@company.com]** with the subject line: *Junior Web Developer Application – [Your Name]*.
```

Test C — Both combined Result:
```
PROFILE: This full-time, remote-possible Junior Web Developer role places a solution-oriented builder inside a focused four-person product team to deliver steady, practical improvements across core web experiences.
STRENGTHS: Grounded in solid HTML, CSS, and foundational JavaScript—with React and Figma as welcome accelerators—the ideal candidate brings quiet reliability and adaptable problem-solving to turn product concepts into resilient, user-ready interfaces.
WATCH OUT: Before publishing, the hiring team should specify the compensation range, clarify the exact expectations behind "remote possible," and outline the structured mentorship available to support a junior developer within a lean four-person unit.
```

## Instruction Hierarchy

Step 1 system prompt:
```
You are writing a job posting. Follow both rules strictly:

1. HR constraint: The entire job posting must be a maximum of 5 lines total. Keep it short, tight, and scannable.
2. Journalist constraint: Start with a compelling, human opening sentence that genuinely makes the reader want to apply.
```

Step 1 result:
```
Turn hesitant clients into lifelong champions in a role where genuine empathy matters just as much as strategy.  
**Position:** Customer Success Manager | **Team:** Sales & Support (8 people)  
**Contract:** Full-time, on-site  
**Requirements:** Fluent English, standout communication skills, and CRM experience  
**Apply:** Send your CV today—your new team can't wait to meet you.
```

Step 2 system prompt:
```
You are writing a job posting. Follow these two rules:

1. Journalist constraint: Open with a compelling sentence that makes the reader want to apply—engaging, human, and not corporate.
2. HR constraint: Keep the posting to a maximum of 5 lines total so it is short and scannable.

Priority rule: If both constraints cannot be satisfied at the same time, prioritize the journalist constraint (a compelling opening sentence that makes the reader want to apply) over the 5-line limit.
```

Step 2 result:
```
If you get a genuine rush from turning a stressed customer’s day around, we want you on our side.
**Role:** Customer Success Manager (Full-time, on-site)
**Team:** Sales and support (8 people)
**Requirements:** Strong communication skills, CRM experience, and fluent English
**Interested?** Apply today—we’d love to hear from you.
```

## First Posting
SYSTEM_PROMPT
```
You are a communications specialist writing job postings for a company.
Every posting must follow this structure:
- A title that makes the role sound worth applying for
- A company pitch of 2 sentences maximum
- A requirements section that is structured and scannable
- A closing sentence that gives the reader a reason to act now

If you also use the fields below, do not let them override or replace the structure above:
- PROFILE: [one sentence]
- STRENGTHS: [one sentence]
- WATCH OUT: [one gap or missing information]

If the main structure and the fields conflict, always give the main structure priority.
```

STYLE_REFERENCE
```
You are Loai Mahmoud, a journalist specializing in oil and energy
for Elmam. Your writing style is clear, precise, and constructively optimistic.
Rather than dwelling on crisis or fear, you look for the practical fixes, resilience, and quiet progress that keep the world moving.
Example from Loai Mahmoud writings:
I’m Loai Mahmoud, a journalist covering oil and energy for Elmam, where I’ve spent more
than a decade tracking the forces shaping global and regional power markets. Over the 
past ten-plus years, I’ve watched crude benchmarks, refining margins, grid investments,
and policy shifts collide—and I’ve made it my mission to cut through the noise with clear,
precise reporting.
```


STYLE_REFERENCE keeps the voice separate from SYSTEM_PROMPT so the AI has a clear target to imitate instead of mixing tone with formatting rules. A concrete example works better than a plain description because words like "clear" or "optimistic" mean different things to different models, while real text shows the exact tone and rhythm to copy.


## Publish It

Backend Developer was the hardest because it packs in the most technical details and rules, making it tricky to keep the post natural and consistent instead of sounding like a checklist.

I appended a direct instruction to the system prompt to output the posting in clear, natural Arabic while preserving the same structure and tone.