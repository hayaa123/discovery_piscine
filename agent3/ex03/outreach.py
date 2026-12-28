"""
outreach.py
--------
Base script for Agentic 3x0 - Feed the Machine

This script:
1. Loads your API key from the .env file
2. Reads client profiles from clients.txt
3. Sends each profile to the AI with your prompts
4. Generates index.html with the generated emails

Unlike the previous scripts, this one passes real external data
to the AI automatically. You do not type context by hand.

Usage:
    python3 outreach.py
"""

import html
import json
import os
import re
import sys
import urllib.error
import urllib.request


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.4   # Low enough for consistent tone, enough for natural writing
MAX_TOKENS     = 850   # Headroom so reasoning tokens don't leave content empty

SCRIPT_DIR              = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE        = os.path.join(SCRIPT_DIR, "index.html")
HTML_EMAILS_PLACEHOLDER = "<!-- CLIENT_EMAILS -->"
CLIENTS_FILE            = os.path.join(SCRIPT_DIR, "clients.txt")


# ============================================================
# HTML template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Data-driven. Personal. Actually sent.</p>
        </div>
    </header>

    <main class="container">
        <div class="emails-list">
            <!-- CLIENT_EMAILS -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const list = document.querySelector(".emails-list");
        if (list && list.children.length === 0) {
            list.innerHTML = '<p class="empty-state">Run outreach.py to see outreach emails here.</p>';
        }
    </script>
</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.
    Returns the response as a plain string.
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            raw_msg = data["choices"][0]["message"]
            content = (raw_msg.get("content") or "").strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    if not content:
        print("  [WARNING] Received empty email content from the model.")
    else:
        print("  Response received.")
    print()

    return content


# ============================================================
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """
    Read client profiles from a text file.
    Profiles are separated by '---' on its own line.
    Returns a list of profile strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as outreach.py.")
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            clients.append(clean)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================

def generate_html(email_entries: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Generate index.html from the embedded template with injected emails.
    Each item in email_entries is a tuple: (card_label, email_content).
    """
    html_emails = []
    for card_label, email_content in email_entries:
        lines = email_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{html.escape(line.strip())}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        safe_label = html.escape(card_label)
        html_emails.append(
            f'        <div class="email-card">\n'
            f'            <div class="email-number">{safe_label}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )

    all_emails = "\n\n".join(html_emails)
    rendered_html = HTML_TEMPLATE.replace(HTML_EMAILS_PLACEHOLDER, all_emails)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(rendered_html)

    print(f"  {len(email_entries)} email card(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================

ORIGINAL_SYSTEM_PROMPT = """
You are a sales representative writing short, personalized outreach emails.

Rules:
- Use only facts explicitly stated in the client profile; never invent or assume anything.
- Address the recipient by name.
- Reference at least 2 specific details from the client profile.
- Keep the email to 5 to 8 lines total (including greeting, body, call to action, and sign-off).
- End with a clear call to action.
- Do not use bracketed placeholders like [Name] or [Company].
- Output only the email text.
"""

UPDATED_SYSTEM_PROMPT = """
You are a sales representative writing short, personalized outreach emails.

Rules:
- Use only facts explicitly stated in the client profile; never invent names, companies, roles, or product features.
- Acknowledge that profile details may have changed using natural conditional phrasing (e.g., "If you are still overseeing...", "Assuming your team still relies on...") — do NOT apologize or add a disclaimer.
- Address the recipient by name.
- Reference at least 2 specific details from the client profile.
- Keep the email to 5 to 8 lines total with no blank lines.
- End with a clear call to action.
- Sign off strictly with: "Best regards, Sales Representative"
- Output only the email text.
"""

USER_PROMPT_TEMPLATE = """
Client profile:
{client_profile}

Write a short personalized outreach email tailored specifically to this client's industry, role, and pain point.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    clients = load_clients()
    print(f"\n  Found {len(clients)} client profile(s) in '{CLIENTS_FILE}'.")

    email_entries = []
    for index, client_profile in enumerate(clients, start=1):
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=client_profile)

        original_email = call_ai(ORIGINAL_SYSTEM_PROMPT, user_prompt)
        email_entries.append((f"Client {index} — Original", original_email))

        updated_email = call_ai(UPDATED_SYSTEM_PROMPT, user_prompt)
        email_entries.append((f"Client {index} — Updated (Data Uncertainty)", updated_email))

    generate_html(email_entries)