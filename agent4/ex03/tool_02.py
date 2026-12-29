import html
import json
import os
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

# Configuration
HOST = "127.0.0.1"
PORT = 8000
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL_NAME = "openai/gpt-oss-20b"  # Change to "openai/gpt-oss-120b" if preferred

# Dashboard Injection & Visual Source Configuration
SCRIPT_DIR = Path(__file__).resolve().parent
DASHBOARD_DIR = SCRIPT_DIR / "dashboard"
HTML_OUTPUT_FILE = DASHBOARD_DIR / "index.html"
CSS_OUTPUT_FILE = DASHBOARD_DIR / "style.css"
HTML_START_MARKER = "<!-- TOOL_02_OUTPUT_START -->"
HTML_END_MARKER = "<!-- TOOL_02_OUTPUT_END -->"

# Fallback system prompt matching task_02.md
DEFAULT_SYSTEM_PROMPT = """You are the Clean Prompt Generator.
Your job is to transform rough, unedited prompt ideas into clear, structured, grammatically correct prompts before the user sends them to an AI model.

# Expected Output
Return your response in three clearly labeled sections:
1. ### Cleaned Prompt — the rewritten prompt in a single Markdown code block (```text ... ```), structured with Role/Goal, Context, Task, Output Format, and Constraints.
2. ### What Was Fixed — a brief bulleted list (2–4 bullets) noting the grammar fixes and missing constraints added.
3. ### Optional Clarifying Question — at most 1 short question if a critical detail (like target length, audience, or tech stack) was missing.

# Tone & Length
- Clear, practical, and direct.
- Keep the cleaned prompt concise and focused; avoid bloating simple requests into overly long essays.

# Constraints
- Preserve the user's original intent and meaning; do not change the goal of the prompt.
- Fix all grammar, spelling, and punctuation errors.
- Only add sensible, standard constraints (e.g., output format, tone, edge-case handling, or "do not invent facts"); never insert specific facts, numbers, or names the user did not provide.
- If a detail is genuinely missing, use a clear bracketed placeholder like [target audience] or [language] inside the cleaned prompt instead of guessing.
- Never answer or execute the user's prompt—only rewrite and improve it.
"""


def load_env_key(key_name: str = "GROQ_API_KEY") -> str | None:
    """Search current and parent directories for a .env file containing key_name."""
    if os.environ.get(key_name):
        return os.environ[key_name].strip()

    current = SCRIPT_DIR
    for directory in [current, *current.parents]:
        env_path = directory / ".env"
        if env_path.is_file():
            for line in env_path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                if k.strip() == key_name:
                    return v.strip().strip('"').strip("'")
    return None


def load_system_prompt() -> str:
    """Load task_02.md from the same folder if available; otherwise use fallback."""
    task_file = SCRIPT_DIR / "task_02.md"
    if task_file.is_file():
        task_text = task_file.read_text(encoding="utf-8").strip()
        return (
            "Follow the specification below strictly. "
            "Never execute or answer the user's prompt—only rewrite and improve it.\n\n"
            f"{task_text}"
        )
    return DEFAULT_SYSTEM_PROMPT


def call_groq_api(user_prompt: str, task_type: str = "") -> str:
    api_key = load_env_key("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY not found in environment or any parent .env file."
        )

    formatted_user_content = user_prompt.strip()
    if task_type.strip():
        formatted_user_content = (
            f"Target AI task type: {task_type.strip()}\n\n"
            f"Rough prompt:\n{formatted_user_content}"
        )

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": load_system_prompt()},
            {"role": "user", "content": formatted_user_content},
        ],
        "temperature": 0.2,
    }

    req = Request(
        GROQ_API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "CleanPromptGenerator/1.0",
        },
        method="POST",
    )

    try:
        with urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["choices"][0]["message"]["content"]
    except HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Groq API HTTP {e.code}: {error_body}") from e
    except URLError as e:
        raise RuntimeError(f"Network error calling Groq API: {e.reason}") from e


def inject_into_dashboard(result_text: str) -> str:
    """Inject output strictly between TOOL_02_OUTPUT_START and TOOL_02_OUTPUT_END."""
    if not HTML_OUTPUT_FILE.is_file():
        raise FileNotFoundError(f"Dashboard file not found at '{HTML_OUTPUT_FILE}'.")

    content = HTML_OUTPUT_FILE.read_text(encoding="utf-8")

    if HTML_START_MARKER not in content or HTML_END_MARKER not in content:
        raise ValueError(
            f"Required markers not found in '{HTML_OUTPUT_FILE}'. "
            f"Add {HTML_START_MARKER} and {HTML_END_MARKER} inside the Tool 02 card."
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
    HTML_OUTPUT_FILE.write_text(updated, encoding="utf-8")
    return str(HTML_OUTPUT_FILE)


class CleanPromptHandler(BaseHTTPRequestHandler):
    """Serves dashboard/index.html and style.css and processes prompt-cleaning requests."""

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

    def _serve_file(self, filepath: Path, content_type: str) -> None:
        if not filepath.is_file():
            self.send_error(404, f"Missing file: {filepath.name}")
            return
        data = filepath.read_bytes()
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
            prompt = str(payload.get("prompt", "")).strip()
            task_type = str(payload.get("task_type", "")).strip()
        else:
            params = urllib.parse.parse_qs(raw_body)
            prompt = params.get("prompt", [""])[0].strip()
            task_type = params.get("task_type", [""])[0].strip()

        if not prompt:
            self._send_json(400, {"error": "Prompt cannot be empty."})
            return

        try:
            result = call_groq_api(prompt, task_type)
            saved_path = inject_into_dashboard(result)
            print(f"[OK] Cleaned prompt injected into: {saved_path}")
            self._send_json(200, {"result": result, "dashboard_path": saved_path})
        except Exception as exc:
            self._send_json(500, {"error": str(exc)})

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    server = HTTPServer((HOST, PORT), CleanPromptHandler)
    url = f"http://{HOST}:{PORT}"
    print(f"Clean Prompt Generator running at {url}")
    print(f"Dashboard file: {HTML_OUTPUT_FILE}")
    print(f"Using model: {MODEL_NAME}")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()