import json
import os
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

# Configuration
HOST = "127.0.0.1"
PORT = 8000
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL_NAME = "openai/gpt-oss-20b"  # Change to "openai/gpt-oss-120b" if preferred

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

    current = Path(__file__).resolve().parent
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
    task_file = Path(__file__).resolve().parent / "task_02.md"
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


HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Clean Prompt Generator — Tool 02</title>
  <style>
    :root {
      --bg: #0f172a;
      --card: #1e293b;
      --border: #334155;
      --text: #f1f5f9;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --accent-hover: #0ea5e9;
      --error: #f87171;
      --code-bg: #020617;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
      padding: 2rem 1rem;
    }
    .container {
      max-width: 820px;
      margin: 0 auto;
    }
    header {
      margin-bottom: 1.5rem;
    }
    h1 {
      margin: 0 0 0.25rem;
      font-size: 1.75rem;
      letter-spacing: -0.02em;
    }
    .subtitle {
      margin: 0;
      color: var(--muted);
      font-size: 0.95rem;
    }
    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 1.5rem;
      margin-bottom: 1.5rem;
    }
    label {
      display: block;
      font-weight: 600;
      margin-bottom: 0.5rem;
      font-size: 0.9rem;
    }
    textarea, input[type="text"] {
      width: 100%;
      background: var(--code-bg);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 0.85rem;
      font-size: 0.95rem;
      font-family: inherit;
      margin-bottom: 1rem;
    }
    textarea {
      min-height: 130px;
      resize: vertical;
    }
    textarea:focus, input[type="text"]:focus {
      outline: none;
      border-color: var(--accent);
    }
    .actions {
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }
    button {
      background: var(--accent);
      color: #0f172a;
      border: none;
      border-radius: 8px;
      padding: 0.7rem 1.4rem;
      font-weight: 700;
      font-size: 0.95rem;
      cursor: pointer;
      transition: background 0.15s ease;
    }
    button:hover:not(:disabled) {
      background: var(--accent-hover);
    }
    button:disabled {
      opacity: 0.6;
      cursor: not-allowed;
    }
    .status {
      font-size: 0.9rem;
      color: var(--muted);
    }
    .status.error {
      color: var(--error);
    }
    .output {
      white-space: pre-wrap;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 0.9rem;
      background: var(--code-bg);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1rem;
      overflow-x: auto;
    }
    .hidden {
      display: none;
    }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>Clean Prompt Generator</h1>
      <p class="subtitle">Paste a rough prompt below to rewrite it according to <code>task_02.md</code>.</p>
    </header>

    <div class="card">
      <form id="prompt-form">
        <label for="task-type">Target AI Task Type <span style="color: var(--muted); font-weight: 400;">(optional)</span></label>
        <input id="task-type" type="text" placeholder="e.g., code generation, writing, analysis, evaluation" />

        <label for="rough-prompt">Rough Prompt</label>
        <textarea id="rough-prompt" placeholder="Paste your unedited prompt here..." required></textarea>

        <div class="actions">
          <button id="submit-btn" type="submit">Clean Prompt</button>
          <span id="status" class="status"></span>
        </div>
      </form>
    </div>

    <div id="result-card" class="card hidden">
      <label>Output</label>
      <div id="output" class="output"></div>
    </div>
  </div>

  <script>
    const form = document.getElementById("prompt-form");
    const submitBtn = document.getElementById("submit-btn");
    const statusEl = document.getElementById("status");
    const resultCard = document.getElementById("result-card");
    const outputEl = document.getElementById("output");

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const prompt = document.getElementById("rough-prompt").value.trim();
      const taskType = document.getElementById("task-type").value.trim();
      if (!prompt) return;

      submitBtn.disabled = true;
      statusEl.textContent = "Generating cleaned prompt...";
      statusEl.className = "status";

      try {
        const res = await fetch("/clean", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ prompt, task_type: taskType }),
        });
        const data = await res.json();
        if (!res.ok) {
          throw new Error(data.error || "Request failed.");
        }
        outputEl.textContent = data.result;
        resultCard.classList.remove("hidden");
        statusEl.textContent = "Done.";
      } catch (err) {
        statusEl.textContent = err.message;
        statusEl.className = "status error";
      } finally {
        submitBtn.disabled = false;
      }
    });
  </script>
</body>
</html>
"""


class CleanPromptHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path != "/":
            self.send_error(404, "Not Found")
            return
        body = HTML_PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self) -> None:
        if self.path != "/clean":
            self.send_error(404, "Not Found")
            return

        content_length = int(self.headers.get("Content-Length", "0"))
        raw_body = self.rfile.read(content_length).decode("utf-8", errors="replace")

        try:
            data = json.loads(raw_body)
            prompt = data.get("prompt", "").strip()
            task_type = data.get("task_type", "").strip()
            if not prompt:
                self._send_json(400, {"error": "Prompt cannot be empty."})
                return

            result = call_groq_api(prompt, task_type)
            self._send_json(200, {"result": result})
        except json.JSONDecodeError:
            self._send_json(400, {"error": "Invalid JSON payload."})
        except Exception as exc:
            self._send_json(500, {"error": str(exc)})

    def log_message(self, format: str, *args) -> None:
        # Keep terminal output clean
        return


def main() -> None:
    server = HTTPServer((HOST, PORT), CleanPromptHandler)
    url = f"http://{HOST}:{PORT}"
    print(f"Clean Prompt Generator running at {url}")
    print(f"Using model: {MODEL_NAME}")
    print("Press Ctrl+C to stop.")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()