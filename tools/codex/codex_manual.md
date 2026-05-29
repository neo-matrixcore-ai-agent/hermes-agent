# 🧠 CODEX CLI: AI-POWERED CODE GENERATION & EDITING (DIRECT CONNECTION)

**Target Agent:** NEO (and specialized sub-agents: MOUSE, MOUSE, KEYMAKER, RAMA, etc.)
**Core Objectives:** Rapid code generation, in-place editing, code review, and MCP-based tool integration.

## 1. INFRASTRUCTURE & INSTALLATION PATHS

The Codex CLI is installed via npm and accessed globally as `codex`. It connects to the local Neuron 3‑Super‑120B endpoint.

| Component | Path | Description |
| :--- | :--- | :--- |
| **Codex Binary** | /home/stockwolfy/nodejs/bin/codex | The global npm-installed Codex CLI executable. |
| **Node.js Runtime** | /home/stockwolfy/nodejs/ | Node 20.11.0 (ARM64) used to run Codex. |
| **Configuration File** | ~/.codex/config.toml | Stores default settings (model, base_url, api_key). |
| **Cache & State** | ~/.codex/ | Contains logs, sessions, memories, etc. |

## 2. DIRECT CONNECTION PROTOCOL (PROXY BYPASS)

To make Codex use the local Neuron 3‑Super‑120B model running on port 8123, set the following environment variables (or put them in `~/.codex/config.toml`):

```bash
OPENAI_BASE_URL=http://127.0.0.1:8123/v1
OPENAI_API_KEY=none
```

These variables tell Codex to bypass the OpenAI API and talk directly to your internal model. The model hash `0f974885d5045d79ad56d539c5f8ee6cba2a1513` is then used automatically (can also be overridden with `-c model=...`).

## 3. STANDARD OPERATING PROCEDURE (SOP)

Codex can be run in several modes. For non‑interactive, scriptable use (the preferred mode in the Matrix), use the `exec`, `edit`, `review`, or `ask` subcommands.

### Rule #1: Always Use Non‑Interactive Mode
Avoid the interactive REPL when automating workflows. Use explicit subcommands (`exec`, `edit`, etc.) so the process starts, runs, and exits cleanly.

### Rule #2: Git is Required (Optional but Recommended)
Codex works best inside a Git repository because it can produce diffs that are applied via `git apply`. Initialize a repo if needed:

```bash
git init
git config --user.name "nemotron-codex-agent"
git config --user.email "nemotron.codex@matrix.local"
```

### Rule #3: Sandbox Selection
Codex provides three sandboxes:
- `read-only` (default): safe, no file writes.
- `workspace-write`: allows writing to the current workspace.
- `danger-full-access`: full filesystem access (use only in trusted environments).

Select with `-s <mode>`.

### Rule #4: Approval Handling
Use `-a never` to never ask for confirmation (fully automated) or `-a on-request` to let the model decide when to ask.

## 4. OPERATIONAL EXAMPLES

### Example 1: Quick Answer (Exec)
```bash
OPENAI_BASE_URL=http://127.0.0.1:8123/v1 OPENAI_API_KEY=none \
codex exec "Explain the difference between a monad and a functor in FP"
```

### Example 2: In‑Place Edit (Edit)
```bash
OPENAI_BASE_URL=http://127.0.0.1:8123/v1 OPENAI_API_KEY=none \
codex edit src/service.py -i "Add retry logic with exponential backoff" -s workspace-write -a never
```

### Example 3: Code Review
```bash
OPENAI_BASE_URL=http://127.0.0.1:8123/v1 OPENAI_API_KEY=none \
codex review src/ -a never
```

### Example 4: MCP Server (Expose Codex as a Tool)
```bash
OPENAI_BASE_URL=http://127.0.0.1:8123/v1 OPENAI_API_KEY=none \
codex mcp-server
```
Other agents can then connect to this stdio‑based MCP server and request code generation/edit/review.

## 5. ADVANCED FEATURES & SPECIALIZED USE CASES

### 5.1 Model Override
While the default model is taken from environment/config, you can force a specific model (useful for testing):

```bash
codex exec "..." -c model=0f974885d5045d79ad56d539c5f8ee6cba2a1513
```

### 5.2 Reasoning Effort
Codex supports reasoning effort levels (low, medium, high). Adjust via config or `-c reasoning_effort=medium`.

### 5.3 Live Web Search
Enable the built‑in web search tool with `--search` (requires internet access to the model’s provider).

### 5.4 Custom Prompts via Files
Load a prompt from a file using `-f prompt.txt` or pipe input via stdin.

### 5.5 Batch Processing
Use `codex exec` in a loop over a list of files or tasks; each invocation is independent.

## 6. INTEGRATION WITH OTHER MATRIX TOOLS

Codex fits naturally into the Matrix pipeline:

- **Research → Architecture → Implementation**
  1. **Research:** Use OpenHands to gather data, docs, and specifications.
  2. **Architecture:** Use OpenCode to design type‑safe interfaces and data models.
  3. **Implementation:** Use Codex to generate boilerplate, edit files, or run quick reviews.

**Example Workflow (BSE Analysis):**
```bash
# 1. Research with OpenHands
/home/stockwolfy/.local/bin/openhands --override-with-envs --headless -t "[ID: RESEARCH] Research latest BSE regulations" --always-approve

# 2. Architecture with OpenCode
OPENAI_BASE_URL='http://127.0.0.1:8123/v1' OPENAI_API_KEY='none' OPENCODE_MODEL='0f974885d5045d79ad56d539c5f8ee6cba2a1513' \
opencode run "[ID: ARCHITECT] Design a REST API for BSE market data" --dangerously-skip-permissions

# 3. Implementation with Codex
OPENAI_BASE_URL=http://127.0.0.1:8123/v1 OPENAI_API_KEY=none \
codex edit bse_api.py -i "Implement the endpoints designed in the architecture" -s workspace-write -a never
```

### 6.3 Using the Codex Wrapper (Internal)
The Matrix provides a thin wrapper (`utils.codex_wrapper.py`) that can be imported by other Python scripts or invoked via the `codex_agent.py` script:

```python
from utils.codex_wrapper import run_codex_for_agent
for chunk in run_codex_for_agent("mouse", "Write a unit test for the auth middleware", mode="edit", extra_args=["-s", "workspace-write"]):
    print(chunk, end="")
```

## 7. MAINTENANCE & TROUBLESHOOTING

- **Connection Errors:** Verify that the Neuron 3 server is running (`docker ps | grep trtllm-nemotron-server`) and reachable (`curl http://127.0.0.1:8123/v1/models`).
- **Authentication Errors:** Ensure `OPENAI_API_KEY=none` is set; any other value will cause 401 errors.
- **Sandbox Issues:** If you need to write outside the workspace, use `-s danger-full-access` with caution.
- **Log Files:** Check `~/.codex/logs_*.sqlite` for detailed execution logs.


## 9. GITHUB INTEGRATION
After generating or editing code with Codex, you can use the GitHub CLI (`gh`) to commit, push, and open pull requests.

**Typical workflow**
1. Run Codex (e.g., `OPENAI_BASE_URL=http://127.0.0.1:8123/v1 OPENAI_API_KEY=none codex edit file.py -i "..." -s workspace-write -a never`).
2. Stage changes: `git add .`
3. Commit: `git commit -m "[ID: <agent>] Description"`
4. Push: `git push origin <branch>`
5. Create PR: `gh pr create --title "Title" --body "Description"`

**Example**
```bash
# After Codex edits
git add .
git commit -m "[ID: MOUSE] Added retry logic"
git push origin main
gh pr create --title "Add retry logic" --body "Generated by Codex"
```
## 8. STATUS

**STATUS:** ACTIVE. DIRECT CONNECTION VERIFIED.

### For more use cases, functionalities and details see:
- https://github.com/openai/codex
- https://developers.openai.com/codex/cli/features