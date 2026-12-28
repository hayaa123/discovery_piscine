## Data vs Invention

Test A — no data, generic prompt result:
```
Subject: Cutting down admin time at [Organization Name]

Hi [First Name],

With how busy things are in healthcare right now, I know keeping staff focused on patient care—rather than buried in manual admin work—is a constant priority. 

At [Your Company], we help practices like [Organization Name] streamline [specific workflow, e.g., patient intake and scheduling] in a single, fully HIPAA-compliant platform. Healthcare teams using our software typically cut administrative hours by [X]% and significantly reduce patient no-shows.

Would you be open to a brief 10-minute call next week to see if this could help lighten the load for your team?

Best regards,

[Your Name]  
[Your Title], [Your Company]  
[Contact Information / Link]
```

Test B — with real data result:
```
Subject: Preparing MediCare Solutions for your Q3 audit

Hi Sophie,

As the Operations Manager at MediCare Solutions, overseeing a 120-employee healthcare team comes with plenty of demands. Relying on Excel and paper-based patient records without a centralized patient data system can quickly create a heavy manual workload.

With your Q3 audit approaching, I wanted to reach out to see how your search for a new solution is going. Our software helps teams centralize their patient data and reduce manual workloads. 

Would you be open to a brief call to discuss what MediCare Solutions needs ahead of Q3?

Best regards,

[Your Name]  
Sales Representative  
[Company Name]
```

## Reading the Room
Result without system prompt:
```
Hi Sophie,
MediCare Solutions, a 120-employee healthcare organization, currently uses Excel and paper-based patient records.
With no centralized patient data system and a heavy manual workload, I understand you are looking for a solution before your Q3 audit.
As Operations Manager, would you be open to connecting to discuss what you need for MediCare Solutions ahead of the audit?
Best regards, [Your Name]
```

Result with system prompt:
```
Hi Sophie,
As Operations Manager at MediCare Solutions, managing operations for 120 employees in healthcare while using Excel and paper-based patient records creates a heavy manual workload without a centralized patient data system.
Since you are looking for a solution before your Q3 audit, I wanted to reach out.
Are you available for a brief conversation to discuss what specific requirements you need in a new system ahead of Q3?
Best regards, Sales Representative
```

## First Email

SYSTEM_PROMPT:
```
You are a sales representative at a software company.
Write short, personalized outreach emails based strictly on the provided client profile.

Rules:
- Never invent or assume any information not explicitly stated in the client profile.
- Address the recipient by name.
- Reference at least 2 specific details from the client profile.
- Keep the email concise: 5 to 8 lines maximun including signoff signature and the welcoming message.
- End with a clear call to action.
- Do not use placeholders like [Name] or [Company].
- Output only the finished email.
```

USER_PROMPT_TEMPLATE:
```
Client profile:
{client_profile}

Write a short personalized outreach email for this client.
```

## Three Clients No Excuses

The hardest client to write for is a prospect whose profile data is outdated or stale (such as a contact who recently changed roles or has a pain point that no longer applies), because the "do not invent" constraint forbids guessing new facts while repeating outdated claims makes the outreach inaccurate. Keeping the email strictly grounded in what is explicitly verified in the profile—while avoiding unverified assumptions—is essential to prevent misleading or irrelevant pitches.

System prompt addition used to handle outdated or uncertain data:
- Acknowledge that profile details may have changed using natural conditional phrasing (e.g., "If you are still overseeing...", "Assuming your team still relies on...") — do NOT apologize or add a disclaimer.