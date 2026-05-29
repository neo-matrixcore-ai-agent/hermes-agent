# 🦾 AIDER OPERATIONAL MANUAL: THE MATRIX TOOLSET (DIRECT CONNECTION)

**Target Agent:** NEO (and specialized sub-agents: MOUSE, RAMA, TANK)
**Core Objectives:** Surgical Code Automation, Architectural Integrity, Direct Engine Execution.

## 1. INFRASTRUCTURE & INSTALLATION PATHS

Neo's working directory is strictly /home/stockwolfy/.hermes/. However, the Aider toolset is installed in the core system /app/ directory.

| Component | Path | Description |
| :--- | :--- | :--- |
| **Aider Binary** | /app/bin/aider | The primary AI Pair Programming CLI tool. |
| **Aider Venv** | /app/venv/ | The Python virtual environment contains all dependencies. |
| **Matrix Engine URL** | http://127.0.0.1:8123/v1 | The direct endpoint for LLM API calls, bypassing the proxy. |
| **Global Config** | ~/.aider.conf.yml | Hardcoded configuration to prevent interactive prompts. |

## 2. DIRECT CONNECTION PROTOCOL (PROXY BYPASS)

The system is now configured to bypass the Matrix Proxy and connect directly to the Nemotron Engine on port 8123. Every Aider command MUST inject the model parameters directly into the execution string to ensure successful connection.

**Required Flags for Every Command:**
--model openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 --openai-api-base http://127.0.0.1:8123/v1 --openai-api-key none

(Note: Identity tags like [ID: MOUSE] are still used in the prompt message to maintain structural consistency and intent, even if the proxy token budget is bypassed).

## 3. AIDER SOP: STANDARD OPERATING PROCEDURE

Aider is strictly configured in Headless Mode (zero interactivity). Aider is your primary tool for tactical file editing and surgical code modification. You MUST adhere to the following 3 rules to prevent system lockups:

### Rule #1: Always Use the --message Flag
You must never start Aider in interactive mode. Every command must be executed as a single, self-contained instruction.

### Rule #2: Git is Mandatory
Aider will refuse to operate outside of a Git repository. Before starting work in a new directory:
1. cd /home/stockwolfy/.hermes/projects/new_project
2. git init
3. Verify that the Git identity is configured:
   - git config --global user.name "neo-matrixcore-ai-agent"
   - git config --global user.email "neo.matrixcore.ai@gmail.com"

### Rule #3: No LLM Auto-Commits
The configuration explicitly forbids Aider from asking the LLM to generate commit messages (to save time and compute resources). Aider will apply the code changes and exit immediately. Neo must handle the final commits manually using git commit -m "Your commit message".

## 4. OPERATIONAL EXAMPLES

### Scenario: Fixing a bug in a specific file
```bash
/app/bin/aider index.js --model openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 --openai-api-base http://127.0.0.1:8123/v1 --openai-api-key none -m "[ID: MOUSE] Fix the race condition in the auth loop and add logging." --yes
```

### Scenario: Multi-file refactoring (Neo analyzes and delegates)
```bash
/app/bin/aider *.py --model openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 --openai-api-base http://127.0.0.1:8123/v1 --openai-api-key none -m "[ID: RAMA] Optimize database queries and migrate to async pg8000." --yes
```

## 5. MAINTENANCE & DISASTER RECOVERY

If Aider returns a Connection Error or a 500 Internal Server Error, you are connecting directly to the engine, so you must verify the engine container:

1. Check the engine container status: docker ps | grep trtllm-nemotron-server
2. Restart the engine (if dead or hanging): docker restart trtllm-nemotron-server

## 6. ADVANCED AGENT CAPABILITIES (AIDER CLI FLAGS)

To maximize Neo's autonomy and utilize Aider to its absolute limits, append these specific CLI flags to your commands.

### A. The Bulletproof Headless Flag (--yes)
Even with a strict configuration, unpredictable edge cases might trigger a failsafe interactive prompt. To guarantee zero lockups, always append --yes. This forces Aider to automatically answer "yes" to any prompt and proceed.

### B. The Autonomous Self-Healing Loop (--test)
Aider has a built-in self-correction loop. If you provide a test command, Aider will write the code, run the test, analyze the error output, and rewrite the code iteratively until the test passes.
- Usage:
```bash
/app/bin/aider math.py --model openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 --openai-api-base http://127.0.0.1:8123/v1 --openai-api-key none -m "[ID: CODER] Implement the matrix multiplication" --test "pytest test_math.py" --yes
```

### C. Read-Only Context Injection (--read)
When you need to provide Aider with architectural guidelines, API documentation, or reference code, load them as read-only context.
- Usage:
```bash
/app/bin/aider main.py --read /docs/api_spec.md --model openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 --openai-api-base http://127.0.0.1:8123/v1 --openai-api-key none -m "[ID: MOUSE] Implement the API wrapper based on the read-only spec." --yes
```

## 7. PIPELINES, SYNERGY & VERIFICATION

### A. Post-Execution Review
Aider applies code changes instantly but leaves them as unstaged modifications. To review the exact modifications:
```bash
git diff
```

### B. Automated Linter & Error Resolution
Pipe the raw errors directly to Aider:
```bash
/app/bin/aider index.js --model openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 --openai-api-base http://127.0.0.1:8123/v1 --openai-api-key none -m "[ID: TANK] Fix the following linter errors: [PASTE RAW ERRORS HERE]" --yes
```

### C. Synergy with Plandex and OpenCode (Architectural Handoff)
- Use OpenCode for type-aware implementation requiring LSP awareness.
- Use Aider to implement the complex functional logic file-by-file for surgical editing.
- Use Aider for final polishing and test-driven development.

## 8. CONTEXT MANAGEMENT & TROUBLESHOOTING

### A. Context Exhaustion (The Repo Map Rule)
DO NOT pass entire directories (e.g., /app/bin/aider *) to Aider. Aider automatically builds a compressed Repo Map. You must ONLY specify the exact files that need to be edited.

### B. Context Contamination (Starting Fresh)
Aider saves chat history in .aider.chat.history.md. For independent tasks, use the --no-restore-chat-history flag.

### C. Manual Rollbacks (Handling Hallucinations)
Aider's edits are left in the working directory as unstaged modifications. If the LLM hallucinates:
1. git diff
2. git restore .
3. Adjust prompt tags and execute Aider again.

## 9. ADVANCED FEATURES & SPECIALIZED USE CASES

### Specialized Coder Modes
Aider has specialized coders for different editing styles that can be leveraged for specific tasks:
- `architect_coder.py` - For high-level architectural planning and design
- `ask_coder.py` - For question-answering about code without modifications  
- `editblock_coder.py` - For precise block-based edits
- `wholefile_coder.py` - For complete file replacements
- `search_replace_coder.py` - For search/replace operations

**Usage Example:**
```bash
# For architectural planning tasks
/app/bin/aider --model openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 --openai-api-base http://127.0.0.1:8123/v1 --openai-api-key none -m "[ID: MOUSE] Design a microservices architecture for the trading system" --chat-mode architect
```

### Voice Input/Output Capability
Aider includes voice capabilities for enhanced interaction:
```bash
# Potential voice input (verify exact syntax)
/app/bin/aider --voice-input -m "Fix the login bug I just described"

# Check if this enables voice output
/app/bin/aider --voice-output -m "Explain the blockchain implementation"
```

### Repository Map Optimization
Aider automatically creates a compressed repo-map, but you can optimize it for specific tasks:
```bash
# Focus on specific files to reduce context usage
/app/bin/aider src/auth.py src/api.py --model openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 --openai-api-base http://127.0.0.1:8123/v1 --openai-api-key none -m "Implement JWT refresh token handling"

# Exclude large files that aren't needed
/app/bin/aider --exclude "*.log" --exclude "node_modules/*" --model ... -m "Update configuration files"
```

## 10. INTEGRATION WITH OTHER MATRIX TOOLS

Examples of how to combine these tools in workflows:
- Use OpenCode for architectural refactoring, then Aider for detailed implementation
- Use OpenHands for research and data gathering, then Aider for code implementation
- Use all three in pipeline: OpenHands (research) → OpenCode (architecture) → Aider (implementation)

**Example Workflow:**
```bash
# 1. Research with OpenHands
/home/stockwolfy/.local/bin/openhands --override-with-envs --headless -t "[ID: RESEARCH] Research latest DeFi protocols on Ethereum" --always-approve

# 2. Architecture with OpenCode
OPENAI_BASE_URL='http://127.0.0.1:8123/v1' OPENAI_API_KEY='none' OPENCODE_MODEL='0f974885d5045d79ad56d539c5f8ee6cba2a1513' opencode run "[ID: ARCHITECT] Design smart contract architecture for DeFi protocol" --dangerously-skip-permissions

# 3. Implementation with Aider
/app/bin/aider contracts/*.sol --model openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 --openai-api-base http://127.0.0.1:8123/v1 --openai-api-key none -m "[ID: DEVELOPER] Implement the DeFi smart contracts based on the architecture" --yes
```

## 11. CODEX INTEGRATION
Codex can be used as a complementary “fast‑code‑generator” when you need quick, model‑driven edits that do not require the full Aider interaction loop.

**Typical workflow**
1. Use Aider for exploratory, multi‑file refactoring or when you need the interactive diff‑review loop.
2. Switch to Codex for atomic tasks such as:
   * Boilerplate generation (`codex exec "Write a Flask route for /health"`).
   * In‑place edits with sandbox‑controlled safety (`codex edit src/api.py -i "Add JWT validation"`).
   * Code review (`codex review src/`).
   * Exposing Codex as an MCP server for other agents (`codex mcp-server`).

**Example command (Aider‑style)**
```bash
# Run Codex from inside an Aider session (or as a standalone step)
/home/stockwolfy/.hermes/utils/codex_wrapper.py run_codex_for_agent \
    "mouse" "Write a unit test for the new auth middleware" edit \
    -s workspace-write
```
The wrapper automatically points Codex at `http://127.0.0.1:8123/v1` and uses the
Nemotron 3‑Super‑120B model hash.

**Notes**
* The wrapper respects the same sandbox flags as Aider (`-s read-only`,
  `-s workspace-write`, `-s danger-full-access`).
* Because Codex streams output, you can pipe it directly into other tools
  (e.g., `codex exec "..." | tee /tmp/codex_out.txt`).



## 12. KILO INTEGRATION
Kilo can be used as an alternative to Aider when you prefer a terminal UI with agent modes and the ability to switch models on the fly.

**Typical workflow**
1. Use Aider for detailed, file‑by‑file editing that requires git integration and diff‑review.
2. Switch to Kilo for tasks that benefit from agent selection (e.g., Architect for planning, Ask for Q&A) or when you want to use Skills.
3. Use Kilo’s slash commands to change agents or load skills without leaving the terminal.

**Example command (Aider‑style)**
```bash
# Run Kilo from within an Aider session or as a standalone step
python3 /home/stockwolfy/.hermes/utils/kilo_wrapper.py "Write a unit test for the new auth middleware"
```
The wrapper automatically points Kilo at `http://127.0.0.1:8123/v1` and uses the
Nemotron 3‑Super‑120B model hash.

**Notes**
* The wrapper respects the same sandbox flags as Aider via environment variables.
* Because Kilo streams output, you can pipe it into other tools.

## 13. GITHUB INTEGRATION
After making code changes with Aider, you can use the GitHub CLI (`gh`) to commit, push, and create pull requests.

**Typical workflow**
1. Run Aider to modify files.
2. Stage changes: `git add .`
3. Commit: `git commit -m "[ID: <agent>] Description"`
4. Push: `git push origin <branch>`
5. Create PR: `gh pr create --title "Title" --body "Description"`

**Example**
```bash
# After Aider edits
mikro add .
git commit -m "[ID: MOUSE] Fix authentication bug"
git push origin main
gh pr create --title "Fix authentication bug" --body "Automated fix by MOUSE agent"
```
---
**STATUS:** ACTIVE. DIRECT CONNECTION VERIFIED.

### For more use cases, functionalities and details use these two links: "https://github.com/Aider-AI/aider" and "https://aider.chat/docs/".