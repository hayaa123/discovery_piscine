"""
tool_01.py
----------
Exercise 01: Student Pre-Evaluation Checker (Text Criteria + GitHub Repo Edition)

This script:
1. Loads GROQ_API_KEY (and optional GITHUB_TOKEN) from .env
   (current, parent, or root/grandparent directory)
2. Starts a lightweight local web server (http://127.0.0.1:8080) with a form UI
3. Accepts Evaluation Criteria as pasted text and a GitHub repository/folder/file URL
4. Fetches matching text/code/markdown files from GitHub
5. Sends criteria and GitHub submission to Groq (openai/gpt-oss-120b)
6. Injects the result into dashboard/index.html between TOOL_01_OUTPUT_START/END

Usage:
    python3 tool_01.py
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
import base64
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

# ============================================================
# Configuration
# ============================================================

HOST = "127.0.0.1"
PORT = 8080

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.2
MAX_TOKENS = 800

ALLOWED_EXTENSIONS = {
    ".md", ".py", ".txt", ".html", ".css", ".json", ".yaml", ".yml", ".sh"
}
MAX_GITHUB_FILES = 12
MAX_CHARS_PER_FILE = 6000

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DASHBOARD_DIR = os.path.join(SCRIPT_DIR, "dashboard")
HTML_OUTPUT_FILE = os.path.join(DASHBOARD_DIR, "index.html")
HTML_START_MARKER = "<!-- TOOL_01_OUTPUT_START -->"
HTML_END_MARKER = "<!-- TOOL_01_OUTPUT_END -->"

SYSTEM_PROMPT = """You are a Student Pre-Evaluation Checker for 42 Amman peer-evaluations.

Your job is to verify whether a student's submitted exercises meet every requirement on the provided evaluation sheet.

Expected Output Format:
Produce a structured Markdown checklist with exactly these four sections:
1. ### Pass — criteria clearly met, with brief evidence.
2. ### Needs Fix — criteria missing, incomplete, or violating a constraint, with a specific action item for each.
3. ### Unclear / Cannot Verify — criteria that cannot be checked from the provided input.
4. ### Overall Readiness — one-line verdict (`Ready for evaluation` or `Not ready — fix X items first`).

Tone and Length:
- Direct, objective, and constructive (like a fair 42 peer reviewer).
- Concise: no longer than 300 words unless there are more than 10 evaluation criteria.

Strict Constraints:
- Strictly evaluate against the provided evaluation sheet criteria; do not invent extra requirements or deduct points for things not mentioned.
- Never rewrite or generate the missing code/content for the student; only point out what is missing or wrong and how to verify it.
- Flag exact filenames, directory paths, or missing sections whenever they do not match the specification.
- If a criterion cannot be confirmed from the input provided, mark it as `Unclear / Cannot Verify` instead of assuming it passes or fails.
- Do not add motivational fluff, greetings, or sign-offs.
- Output only the finished pre-evaluation checklist.
"""

USER_PROMPT_TEMPLATE = """**Evaluation Criteria:**
{criteria}

**My Submission (from GitHub):**
{submission}"""

DEFAULT_DASHBOARD_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tool 01 — Student Pre-Evaluation Checker</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <main class="container">
        <h1>Student Pre-Evaluation Checker</h1>
        <div class="tool-card">
            {HTML_START_MARKER}
            <p class="empty-state">No pre-evaluation output yet.</p>
            {HTML_END_MARKER}
        </div>
    </main>
</body>
</html>
"""

# ============================================================
# Environment & API Keys
# ============================================================


def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    parent_dir = os.path.dirname(SCRIPT_DIR)
    grandparent_dir = os.path.dirname(parent_dir)
    candidates = [
        os.path.join(SCRIPT_DIR, ".env"),
        os.path.join(parent_dir, ".env"),
        os.path.join(grandparent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print("  Place a '.env' file in one of these directories:")
        print(f"    - {SCRIPT_DIR}/")
        print(f"    - {parent_dir}/")
        print(f"    - {grandparent_dir}/")
        print("  With line: GROQ_API_KEY=your_key_here")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            if "=" not in stripped:
                print(f"  [WARNING] Ignoring invalid .env line {line_number}.")
                continue
            key, value = stripped.split("=", 1)
            os.environ[key.strip()] = value.strip().strip('"').strip("'")


def get_api_key() -> str:
    """Read and validate GROQ_API_KEY."""
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still a placeholder.")
        print("  Update your .env file with a valid Groq API key.")
        print()
        sys.exit(1)
    return key


def get_github_token() -> str:
    """Optional GitHub token from .env to increase rate limits or access private repos."""
    return os.environ.get("GITHUB_TOKEN", "").strip()


# ============================================================
# GitHub URL Parsing & File Fetching
# ============================================================


def parse_github_url(raw_url: str) -> dict:
    """
    Parse URLs like:
    - https://github.com/owner/repo
    - https://github.com/owner/repo/tree/branch/sub/folder
    - https://github.com/owner/repo/blob/branch/path/to/file.md
    """
    cleaned = raw_url.strip().rstrip("/")
    match = re.match(
        r"^https?://github\.com/([^/]+)/([^/]+?)(?:\.git)?(?:/(tree|blob)/([^/]+)(?:/(.+))?)?$",
        cleaned,
    )
    if not match:
        raise ValueError(
            "Invalid GitHub URL. Use a format like "
            "https://github.com/owner/repo or .../tree/branch/folder or .../blob/branch/file.md"
        )

    owner, repo, mode, ref, sub_path = match.groups()
    return {
        "owner": owner,
        "repo": repo,
        "mode": mode or "repo",
        "ref": ref or "",
        "path": (sub_path or "").strip("/"),
    }


def github_api_get(api_url: str):
    """Fetch JSON from GitHub REST API using standard library urllib."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "tool-01-pre-eval-checker",
    }
    token = get_github_token()
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(api_url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def decode_github_file(item: dict) -> str:
    """Decode base64 file content returned by GitHub Contents API."""
    if item.get("encoding") == "base64" and "content" in item:
        raw_bytes = base64.b64decode(item["content"])
        text = raw_bytes.decode("utf-8", errors="replace")
    elif item.get("download_url"):
        req = urllib.request.Request(
            item["download_url"],
            headers={"User-Agent": "tool-01-pre-eval-checker"},
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            text = resp.read().decode("utf-8", errors="replace")
    else:
        return ""

    if len(text) > MAX_CHARS_PER_FILE:
        return text[:MAX_CHARS_PER_FILE] + "\n... [truncated]"
    return text


def fetch_github_submission(github_url: str) -> str:
    """Fetch file tree and text/code/markdown files from a GitHub URL."""
    info = parse_github_url(github_url)
    owner, repo, ref, path = info["owner"], info["repo"], info["ref"], info["path"]

    def contents_endpoint(target_path: str) -> str:
        encoded_path = urllib.parse.quote(target_path) if target_path else ""
        base = f"https://api.github.com/repos/{owner}/{repo}/contents"
        url = f"{base}/{encoded_path}" if encoded_path else base
        if ref:
            url += f"?ref={urllib.parse.quote(ref)}"
        return url

    collected_files = []
    all_paths = []
    queue = [path]
    visited = set()

    while queue and len(collected_files) < MAX_GITHUB_FILES:
        current_path = queue.pop(0)
        if current_path in visited:
            continue
        visited.add(current_path)

        data = github_api_get(contents_endpoint(current_path))
        items = data if isinstance(data, list) else [data]

        for item in items:
            item_type = item.get("type")
            item_path = item.get("path", "")
            if item_type == "dir":
                all_paths.append(f"{item_path}/")
                queue.append(item_path)
            elif item_type == "file":
                all_paths.append(item_path)
                ext = os.path.splitext(item_path)[1].lower()
                if ext in ALLOWED_EXTENSIONS and len(collected_files) < MAX_GITHUB_FILES:
                    content = decode_github_file(item)
                    collected_files.append((item_path, content))

    if not all_paths:
        raise ValueError("No files or folders found at the specified GitHub URL.")

    sections = [
        f"GitHub Source: {github_url}",
        "Discovered Paths:\n" + "\n".join(f"- {p}" for p in all_paths),
    ]
    for file_path, content in collected_files:
        sections.append(f"--- FILE: {file_path} ---\n{content}")

    return "\n\n".join(sections)


# ============================================================
# Groq API Call
# ============================================================


def run_pre_evaluation(criteria: str, submission: str) -> str:
    """Send criteria and submission to Groq and return the checklist text."""
    api_key = get_api_key()
    user_prompt = USER_PROMPT_TEMPLATE.format(
        criteria=criteria.strip(),
        submission=submission.strip(),
    )

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT.strip()},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"].strip()


# ============================================================
# Dashboard HTML Injection
# ============================================================


def inject_into_dashboard(result_text: str) -> str:
    """Inject output between TOOL_01_OUTPUT_START and TOOL_01_OUTPUT_END in dashboard/index.html."""
    os.makedirs(DASHBOARD_DIR, exist_ok=True)

    if os.path.exists(HTML_OUTPUT_FILE):
        with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = DEFAULT_DASHBOARD_HTML

    escaped = html.escape(result_text)
    injected_block = (
        f"{HTML_START_MARKER}\n"
        f'<pre class="tool-output">{escaped}</pre>\n'
        f"{HTML_END_MARKER}"
    )

    if HTML_START_MARKER in content and HTML_END_MARKER in content:
        start_idx = content.index(HTML_START_MARKER)
        end_idx = content.index(HTML_END_MARKER) + len(HTML_END_MARKER)
        updated = content[:start_idx] + injected_block + content[end_idx:]
    else:
        updated = DEFAULT_DASHBOARD_HTML.replace(
            f"{HTML_START_MARKER}\n            <p class=\"empty-state\">No pre-evaluation output yet.</p>\n            {HTML_END_MARKER}",
            injected_block,
        )

    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(updated)

    return HTML_OUTPUT_FILE


# ============================================================
# Browser Form Page
# ============================================================


def render_page(
    github_url_val: str = "",
    criteria_val: str = "",
    result_text: str = "",
    error_text: str = "",
    dashboard_path: str = "",
) -> str:
    """Render the interactive web UI with text evaluation criteria and GitHub URL submission."""
    error_banner = ""
    if error_text:
        error_banner = f'<div class="alert error">{html.escape(error_text)}</div>'

    result_section = ""
    if result_text:
        saved_note = ""
        if dashboard_path:
            saved_note = (
                f'<p class="saved-note">Saved to <code>{html.escape(dashboard_path)}</code> '
                f"between <code>{html.escape(HTML_START_MARKER)}</code> and "
                f"<code>{html.escape(HTML_END_MARKER)}</code>.</p>"
            )
        result_section = f"""
        <section class="card result-card">
            <h2>Pre-Evaluation Result</h2>
            {saved_note}
            <pre class="result-pre">{html.escape(result_text)}</pre>
        </section>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tool 01 — Student Pre-Evaluation Checker</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: #f4f6f9;
            color: #1f2937;
            margin: 0;
            padding: 2rem 1rem;
        }}
        .wrap {{
            max-width: 880px;
            margin: 0 auto;
        }}
        h1 {{
            margin: 0 0 0.25rem;
            font-size: 1.6rem;
        }}
        .subtitle {{
            margin: 0 0 1.5rem;
            color: #4b5563;
        }}
        .card {{
            background: #ffffff;
            border: 1px solid #e5e7eb;
            border-radius: 10px;
            padding: 1.25rem 1.5rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
        }}
        label {{
            display: block;
            font-weight: 600;
            margin-top: 0.9rem;
            margin-bottom: 0.35rem;
        }}
        label:first-child {{
            margin-top: 0;
        }}
        input[type="text"] {{
            width: 100%;
            padding: 0.65rem 0.75rem;
            border: 1px solid #cbd5e1;
            border-radius: 8px;
            font-size: 0.92rem;
            box-sizing: border-box;
        }}
        textarea {{
            width: 100%;
            min-height: 200px;
            padding: 0.75rem;
            border: 1px solid #cbd5e1;
            border-radius: 8px;
            font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
            font-size: 0.88rem;
            box-sizing: border-box;
        }}
        button {{
            margin-top: 1rem;
            background: #111827;
            color: #ffffff;
            border: none;
            border-radius: 8px;
            padding: 0.7rem 1.35rem;
            font-size: 0.95rem;
            font-weight: 600;
            cursor: pointer;
        }}
        button:hover {{
            background: #374151;
        }}
        .alert.error {{
            background: #fef2f2;
            border: 1px solid #fca5a5;
            color: #991b1b;
            padding: 0.85rem 1rem;
            border-radius: 8px;
            margin-bottom: 1rem;
        }}
        .saved-note {{
            font-size: 0.88rem;
            color: #065f46;
            background: #ecfdf5;
            border: 1px solid #a7f3d0;
            padding: 0.6rem 0.8rem;
            border-radius: 6px;
        }}
        pre.result-pre {{
            white-space: pre-wrap;
            background: #111827;
            color: #f9fafb;
            padding: 1rem;
            border-radius: 8px;
            overflow-x: auto;
            line-height: 1.5;
        }}
    </style>
</head>
<body>
    <div class="wrap">
        <h1>Student Pre-Evaluation Checker</h1>
        <p class="subtitle">Paste your evaluation sheet content and enter your GitHub repository URL.</p>
        {error_banner}
        <form class="card" method="POST" action="/">
            <label for="github_url">GitHub Repository / Folder / File URL (Required)</label>
            <input
                type="text"
                id="github_url"
                name="github_url"
                value="{html.escape(github_url_val)}"
                placeholder="https://github.com/owner/repo/tree/main/agent4/ex00"
                required
            >

            <label for="criteria">Evaluation Sheet Content (Required)</label>
            <textarea id="criteria" name="criteria" placeholder="Paste the evaluation sheet criteria here..." required>{html.escape(criteria_val)}</textarea>

            <button type="submit">Run Pre-Evaluation</button>
        </form>
        {result_section}
    </div>
</body>
</html>
"""


class PreEvalHandler(BaseHTTPRequestHandler):
    """HTTP request handler serving the form and processing submissions."""

    def do_GET(self) -> None:
        page = render_page().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)

    def do_POST(self) -> None:
        content_length = int(self.headers.get("Content-Length", "0"))
        raw_body = self.rfile.read(content_length).decode("utf-8", errors="replace")
        params = urllib.parse.parse_qs(raw_body)

        github_url = params.get("github_url", [""])[0].strip()
        criteria_text = params.get("criteria", [""])[0].strip()

        if not criteria_text:
            page = render_page(
                github_url_val=github_url,
                criteria_val=criteria_text,
                error_text="Please paste the evaluation sheet content.",
            ).encode("utf-8")
            self.send_response(400)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            self.wfile.write(page)
            return

        if not github_url:
            page = render_page(
                github_url_val=github_url,
                criteria_val=criteria_text,
                error_text="Please enter your GitHub repository / folder / file URL.",
            ).encode("utf-8")
            self.send_response(400)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            self.wfile.write(page)
            return

        try:
            submission = fetch_github_submission(github_url)
            result = run_pre_evaluation(criteria_text, submission)
            saved_path = inject_into_dashboard(result)
            print(f"\n[OK] Pre-evaluation completed and written to: {saved_path}")
            page = render_page(
                github_url_val=github_url,
                criteria_val=criteria_text,
                result_text=result,
                dashboard_path=saved_path,
            ).encode("utf-8")
            self.send_response(200)
        except ValueError as e:
            page = render_page(
                github_url_val=github_url,
                criteria_val=criteria_text,
                error_text=str(e),
            ).encode("utf-8")
            self.send_response(400)
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")
            page = render_page(
                github_url_val=github_url,
                criteria_val=criteria_text,
                error_text=f"HTTP error {e.code}: {err_body}",
            ).encode("utf-8")
            self.send_response(502)
        except OSError as e:
            page = render_page(
                github_url_val=github_url,
                criteria_val=criteria_text,
                error_text=f"Network / connection error: {e}",
            ).encode("utf-8")
            self.send_response(502)

        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)

    def log_message(self, format: str, *args) -> None:
        return


# ============================================================
# Entrypoint
# ============================================================


def main() -> None:
    load_env()
    get_api_key()

    server = HTTPServer((HOST, PORT), PreEvalHandler)
    url = f"http://{HOST}:{PORT}"
    print()
    print("  === Tool 01: Student Pre-Evaluation Checker ===")
    print(f"  Open this URL in your browser: {url}")
    print("  Press Ctrl+C in the terminal to stop the server.")
    print()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server stopped.\n")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()