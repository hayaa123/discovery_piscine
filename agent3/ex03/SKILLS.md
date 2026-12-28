# SKILLS.md — Sales

## Data vs Invention

**Which specific details appeared in Test B, and why it is more effective:**
Test B customizes the email content based on the client's needs, taking the company size (120 employees), current technologies (Excel and paper-based records), and names (Sophie, Operations Manager at MediCare Solutions) into account. Additionally, it highlights the customer's main pain point—the heavy manual workload caused by lacking a centralized patient data system—and ties it to their upcoming Q3 audit deadline. This makes it much more effective because it feels relevant and timely rather than like a generic template.

**What would happen without "Do not invent":**
The model may start to hallucinate and add information that is not true or unrelated to the customer.

## Reading the Room

Because I used a client with full data, the changes between the two results were minor—mainly phrasing improvements and replacing the [Your Name] placeholder with a general title (Sales Representative). In a sales context, the "do not invent" constraint matters because making up fake facts or unverified claims about a prospect damages trust and credibility immediately.

## First Email
Without the client data, the email would fall back to a generic template filled with bracketed placeholders like [First Name] and [Company Name] alongside vague industry claims. It would completely miss specific pain points, current tools, and deadlines, making it feel impersonal and far less effective as a sales outreach message.

## Three Clients No Excuses

The AI handled the uncertainty by sticking strictly to the facts explicitly listed in the profile and avoiding unverified claims, placeholders, or guesses about outdated roles or pain points. Even with those guardrails, the email still felt natural because it framed the outreach around the verified details smoothly without sounding robotic or defensive.

**3 tips for writing prompts that produce genuinely personalized content from data:**
1. **Anchor the email in specific profile fields, not just the name:** Tell the model to tie the opening line and value proposition directly to the client's industry, role, and stated pain point so every email reads like it was written for that person instead of a swapped-name template.
2. **Pair strict "do not invent" rules with how to handle gaps:** It is not enough to forbid hallucination—tell the model explicitly what to do when a field is missing or uncertain (omit it cleanly or frame it neutrally) and ban bracketed placeholders like `[Your Name]`.
3. **Define exact structure and line budgets upfront:** Spell out whether the subject line, greeting, and sign-off count toward the limit, forbid extra blank lines if your renderer wraps every line in HTML tags, and ask for only the finished email text with no commentary.