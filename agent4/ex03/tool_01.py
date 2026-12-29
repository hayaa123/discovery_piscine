"""
tool_01.py
----------
Exercise 01 / 03: Student Pre-Evaluation Checker (Text Criteria + GitHub Repo Edition)

Serves dashboard/index.html and style.css as the single visual interface,
processes POST requests from the dashboard form, and injects the result strictly
between <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END -->.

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
CSS_OUTPUT_FILE = os.path.join(DASHBOARD_DIR, "style.css")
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
    """Parse GitHub repository, folder, or file URLs."""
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
    """Inject output strictly between TOOL_01_OUTPUT_START and TOOL_01_OUTPUT_END."""
    if not os.path.exists(HTML_OUTPUT_FILE):
        raise FileNotFoundError(f"Dashboard file not found at '{HTML_OUTPUT_FILE}'.")

    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    if HTML_START_MARKER not in content or HTML_END_MARKER not in content:
        raise ValueError(
            f"Required markers not found in '{HTML_OUTPUT_FILE}'. "
            f"Add {HTML_START_MARKER} and {HTML_END_MARKER} inside the Tool 01 card."
        )

    start_idx = content.index(HTML_START_MARKER)
    end_idx = content.index(HTML_END_MARKER) + len(HTML_END_MARKER)

    escaped = html.escape(result_text)
    injected_block = (
        f"{HTML_START_MARKER}\n"
        f'<pre class="tool-output">{escaped}</pre>\n'
        f"{HTML_END_MARKER}"
    )

    updated = content[:start_idx] + injected_block + content[end_idx:]
    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(updated)

    return HTML_OUTPUT_FILE


# ============================================================
# Server Serving dashboard/index.html & Injecting Output
# ============================================================


class PreEvalHandler(BaseHTTPRequestHandler):
    """Serves dashboard/index.html and style.css and processes pre-evaluation requests."""

    def _set_cors_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def _send_json(self, status_code: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self._set_cors_headers()
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _serve_file(self, filepath: str, content_type: str) -> None:
        if not os.path.isfile(filepath):
            self.send_error(404, f"Missing file: {os.path.basename(filepath)}")
            return
        with open(filepath, "rb") as f:
            data = f.read()
        self.send_response(200)
        self._set_cors_headers()
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self._set_cors_headers()
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self) -> None:
        parsed_path = urllib.parse.urlparse(self.path).path
        if parsed_path in ("/", "/index.html"):
            self._serve_file(HTML_OUTPUT_FILE, "text/html; charset=utf-8")
            return
        if parsed_path == "/style.css":
            self._serve_file(CSS_OUTPUT_FILE, "text/css; charset=utf-8")
            return
        self.send_error(404, "Not Found")

    def do_POST(self) -> None:
        content_length = int(self.headers.get("Content-Length", "0"))
        raw_body = self.rfile.read(content_length).decode("utf-8", errors="replace")

        content_type = self.headers.get("Content-Type", "")
        if "application/json" in content_type:
            try:
                payload = json.loads(raw_body or "{}")
            except json.JSONDecodeError:
                self._send_json(400, {"error": "Invalid JSON payload."})
                return
            github_url = str(payload.get("github_url", "")).strip()
            criteria_text = str(payload.get("criteria", "")).strip()
        else:
            params = urllib.parse.parse_qs(raw_body)
            github_url = params.get("github_url", [""])[0].strip()
            criteria_text = params.get("criteria", [""])[0].strip()

        if not criteria_text or not github_url:
            self._send_json(400, {"error": "Both GitHub URL and evaluation criteria are required."})
            return

        try:
            submission = fetch_github_submission(github_url)
            result = run_pre_evaluation(criteria_text, submission)
            saved_path = inject_into_dashboard(result)
            print(f"\n[OK] Pre-evaluation injected into: {saved_path}")
            self._send_json(200, {"result": result, "dashboard_path": saved_path})
        except Exception as exc:
            self._send_json(500, {"error": str(exc)})

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    load_env()
    get_api_key()

    server = HTTPServer((HOST, PORT), PreEvalHandler)
    url = f"http://{HOST}:{PORT}"
    print()
    print("  === Tool 01: Student Pre-Evaluation Checker ===")
    print(f"  Dashboard file: {HTML_OUTPUT_FILE}")
    print(f"  Listening on:   {url}")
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