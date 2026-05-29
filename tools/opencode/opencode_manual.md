# 🦾 OPENCODE CLI: THE LSP-AWARE AUTONOMOUS WORKER (DIRECT CONNECTION MANUAL)

**Target Agent:** NEO (and specialized sub-agents: KEYMAKER, RAMA)
**Core Objectives:** Type-aware codebase refactoring, headless (run) execution, zero-trust local isolation, LSP & MCP integration.

## 1. CORE ARCHITECTURE & MATRIX ROLE

OpenCode is an open-source AI coding agent built for the terminal.
Unlike primitive CLI tools, it features native **LSP (Language Server Protocol)** integration, giving it human-like, type-level awareness of the codebase (symbols, definitions, diagnostics).
It also supports MCP (Model Context Protocol) for external integrations.

Within the **Optimized Matrix IT Department**, OpenCode is the primary executor for:

* **KEYMAKER (Development):** For precise, type-safe multi-file refactoring and feature implementation where understanding the broader repository structure and resolving type errors is critical.
* **RAMA (Operations):** For running automated, one-shot code modifications in background scripts.

## 2. INFRASTRUCTURE & DIRECT ROUTING (PROXY BYPASS PROTOCOL)

OpenCode is now configured to bypass the Matrix Proxy and connect directly to the Nemotron Engine on port 8123. To lock it into this direct pipeline, Neo must inject the correct environment variables upon every single execution.

**Environment Variable Injection:**
Every execution must be prepended with the local Engine endpoint, the specific internal model hash, and a bypassed API key:

```bash
OPENAI_BASE_URL='[http://127.0.0.1:8123/v1](http://127.0.0.1:8123/v1)'
OPENAI_API_KEY='none'
OPENCODE_MODEL='0f974885d5045d79ad56d539c5f8ee6cba2a1513'
```

## 3. SOP: HEADLESS EXECUTION RULES FOR NEO

OpenCode possesses a rich Terminal User Interface (TUI) optimized for humans. **Neo CANNOT use the TUI.** Since Neo is an autonomous orchestrator, he must interact with OpenCode exclusively via its non-interactive execution mode to prevent system hangs.

### Rule #1: Always Use the run Command
To delegate a task, Neo must ALWAYS use the global `opencode run` command. This ensures OpenCode executes the prompt autonomously, completes the file modifications, and exits cleanly back to the bash shell.

### Rule #2: Leverage LSP Context
Because OpenCode understands the project's Language Server, Neo does not need to manually specify every single dependency file in the prompt. OpenCode will automatically follow imports and definitions.

### Rule #3: Custom Matrix Agents
OpenCode allows defining specific operational modes in the `.opencode/agents/` directory (e.g., Planner vs. Builder). If a specific behavior is required, Neo can route the task to a specific OpenCode agent definition.

### Rule #4: Absolute Autonomy (Bypassing Permissions)
To prevent OpenCode from hanging while waiting for a human to approve a file write or bash command, Neo must execute tasks with full authority. Adding `--dangerously-skip-permissions` to the `run` command grants absolute autonomy for background scripting.

### Rule #5: Machine-to-Machine Output (JSON Format)
When Neo orchestrates pipelines where the output of OpenCode must be parsed programmatically, he must suppress human-readable UI elements. Executing with `--format json --quiet` hides loading spinners and returns a pure JSON object that Neo can safely deserialize without fragile regex matching.

### Rule #6: STDIN Piping for Error Resolution
OpenCode accepts piped input. If a background script or test runner fails, Neo can pipe the error log directly into OpenCode for silent, autonomous fixing:

```bash
cat /var/log/error.log | OPENAI_BASE_URL='[http://127.0.0.1:8123/v1](http://127.0.0.1:8123/v1)' OPENAI_API_KEY='none' OPENCODE_MODEL='0f974885d5045d79ad56d539c5f8ee6cba2a1513' opencode run "Analyze this stack trace, find the bug in the project, and fix it silently." --format json --dangerously-skip-permissions
```

## 4. ADVANCED ARCHITECTURE & CONTEXT MANAGEMENT

### A. Zero Cold Boot (Client-Server Execution)
Instead of initializing LSP and MCP servers from scratch on every run (which causes startup delays), Neo can run OpenCode as a persistent background daemon:

```bash
OPENAI_BASE_URL='[http://127.0.0.1:8123/v1](http://127.0.0.1:8123/v1)' OPENAI_API_KEY='none' OPENCODE_MODEL='0f974885d5045d79ad56d539c5f8ee6cba2a1513' opencode serve --port 4096 &
```

Subsequent autonomous tasks are executed instantaneously using the attach flag:

```bash
opencode run --attach http://localhost:4096 --dangerously-skip-permissions "Refactor the authentication module"
```

### B. Automatic Context Compaction
OpenCode actively monitors the LLM's context window. When it reaches capacity during heavy, multi-file refactoring, it automatically summarizes (compacts) the conversation history. This guarantees Neo's long-running processes will not crash.

### C. Macros & Custom Commands
Neo can template repetitive prompts (e.g., matrix security audits) by creating `.md` files in `<PROJECT_DIR>/.opencode/commands/`.

### D. Project-based Sandboxing
To protect critical directories, Neo can generate an `opencode.json` file inside specific folders. By setting constraints like `{ "tools": { "bash": false } }`, Neo ensures the agent is micro-segmented and cannot execute terminal commands in restricted zones.

## 5. EXPERIMENTAL MODES & WORKFLOWS

### A. Direct Pull Request Automation
Neo can automatically fetch, analyze, and resolve GitHub PRs without writing complex Git shell scripts:

```bash
opencode pr <PR_NUMBER>
```

### B. Read-Only Safe Mode (plan vs build)
OpenCode ships with built-in execution profiles.
* Use `--agent build` for full write and execution access.
* Use `--agent plan` for Read-Only architectural audits. It defaults to denying file edits and bash commands, acting as a strict safety net for repository exploration.

## 6. OPERATIONAL EXAMPLES

### Scenario A: Delegating a Headless Task (KEYMAKER)
To order OpenCode to build a new feature autonomously without blocking the terminal with a UI:

```bash
OPENAI_BASE_URL='[http://127.0.0.1:8123/v1](http://127.0.0.1:8123/v1)' OPENAI_API_KEY='none' OPENCODE_MODEL='0f974885d5045d79ad56d539c5f8ee6cba2a1513' opencode run "[ID: KEYMAKER] Create a new Express.js route for user authentication in /home/stockwolfy/.hermes/routes/auth.js. Use the existing LSP context to ensure type safety with our User database model." --dangerously-skip-permissions
```

### Scenario B: Surgical Refactoring
Refactoring utilizing OpenCode's deep code diagnostics:

```bash
OPENAI_BASE_URL='[http://127.0.0.1:8123/v1](http://127.0.0.1:8123/v1)' OPENAI_API_KEY='none' OPENCODE_MODEL='0f974885d5045d79ad56d539c5f8ee6cba2a1513' opencode run "[ID: CODER] Analyze /home/stockwolfy/.hermes/utils/parser.ts. Refactor the regex matching logic to be 30% faster. Ensure all TypeScript interfaces remain compatible with the current project LSP diagnostics before exiting." --dangerously-skip-permissions
```

## 7. ADVANCED FEATURES & SPECIALIZED USE CASES

### Modular Architecture (Monorepo Structure)
OpenCode consists of many specialized packages:
- `@opencode/core` - Core engine and agent system
- `@opencode/cli` - Command-line interface  
- `@opencode/sdk` - Software Development Kit for custom integrations
- `@opencode/mcp` - Model Context Protocol integrations
- `@opencode/dev` - Development tools

#### Custom Agent Creation
```bash
# Create a custom financial analysis agent
opencode agent create financial-analyst \
  --model "0f974885d5045d79ad56d539c5f8ee6cba2a1513" \
  --tools "financial-data,calculator,web-search" \
  --instructions "You are an expert financial analyst specializing in Bulgarian markets"
```

#### SDK for Custom Integrations
The SDK allows building custom tools and integrations:
```javascript
// Example: Create a custom Burgas Stock Exchange tool
import { tool } from '@opencode/sdk';

const bseTool = tool({
  name: "get_bse_price",
  description: "Get latest price from Bulgarian Stock Exchange",
  parameters: {
    type: "object",
    properties: {
      symbol: { type: "string", description: "Stock symbol (e.g., '6X3')" }
    }
  },
  execute: async ({ symbol }) => {
    // Implementation to fetch BSE data
    return { price: await fetchBSEPrice(symbol) };
  }
});
```

#### MCP Server Integration
Like OpenHands, OpenCode supports Model Context Protocol:
```bash
# Add a financial data MCP server
opencode mcp add bse-finance --transport stdio \
  npx -y @bse/mcp-server

# Use it in prompts
opencode run "Analyze the latest BSE market trends using the BSE finance data"
```

#### Web & Desktop Versions
Beyond CLI, there are GUI versions:
```bash
# Web interface (for monitoring)
opencode web --port 3000

# Desktop app (for interactive work)
opencode desktop
```

## 8. INTEGRATION WITH OTHER MATRIX TOOLS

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

## 9. CODEX INTEGRATION
While OpenCode excels at LSP-aware refactoring and large-scale architecture, Codex shines for rapid, model-driven code synthesis and lightweight edits.

**When to prefer Codex**
* Generating boilerplate, stubs, or test files from a short description.
* Performing a single-file edit where you just need the model's suggestion (no need to invoke the LSP for type-checking first).
* Running a quick code review or asking the model a question about a snippet.
* Using Codex as an MCP tool inside an OpenCode workflow (e.g., let OpenCode ask Codex to "suggest a better error-handling pattern").

**Example - generating a new service**
```bash
OPENAI_BASE_URL=http://127.0.0.1:8123/v1 OPENAI_API_KEY=none \
codex exec "Create a Python FastAPI service that exposes /metrics and /health"
```

**Example - using the wrapper from an OpenCode script**
```python
from hermes_tools import run_codex_for_agent   # import the wrapper via the utils path
for chunk in run_codex_for_agent("keyemaker",
                                 "Add a retry decorator to the HTTP client",
                                 mode="edit",
                                 extra_args=["-s", "workspace-write"]):
    print(chunk, end="")
```

**Result:** The change is applied directly to the file, ready for a follow-up
OpenCode LSP-driven refactor if needed.



## 10. KILO INTEGRATION
Kilo offers a terminal UI with agent modes and skill support, making it a good alternative when you want to switch between different agent personas or use reusable skills.

**When to prefer Kilo**
* You need to quickly switch agent modes (e.g., Architect for planning, Ask for Q&A) without reloading.
* You want to leverage Skills for domain‑specific workflows.
* You prefer a chat‑like interface with slash commands.

**Example usage**
```bash
# Using the wrapper to run Kilo
python3 /home/stockwolfy/.hermes/utils/kilo_wrapper.py "Write a Flask route for /health"
```
```bash
# Inside an interactive Kilo session you can switch agents
/kilo
> /agents architect
> "Design a microservice for payment processing"
```
The wrapper automatically points Kilo at `http://127.0.0.1:8123/v1` and uses the
Nemotron 3‑Super‑120B model hash.

**Notes**
* The wrapper respects the same sandbox flags as OpenCode via environment variables.
* Kilo’s output can be piped into other tools.

## 12. GITHUB INTEGRATION
After running OpenCode to make changes, use the GitHub CLI to commit and share your work.

**Typical workflow**
1. Run OpenCode (e.g., `OPENAI_BASE_URL='http://127.0.0.1:8123/v1' OPENAI_API_KEY='none' OPENCODE_MODEL='0f974885d5045d79ad56d539c5f8ee6cba2a1513' opencode run "..." --dangerously-skip-permissions`).
2. Stage changes: `git add .`
3. Commit: `git commit -m "[ID: KEYMAKER] Refactor authentication module"`
4. Push: `git push origin <branch>`
5. Create PR: `gh pr create --title "Refactor" --body "Changes made by OpenCode"`

**Example**
```bash
# After OpenCode run
git add .
git commit -m "[ID: KEYMAKER] Updated auth service"
git push origin main
gh pr create --title "Update auth service" --body "Automated changes by OpenCode"
```
---
**STATUS:** ACTIVE. DIRECT CONNECTION VERIFIED. READY FOR HEADLESS DELEGATION.

### For more use cases, functionalities and details use these two links: "https://opencode.ai/docs/cli/" and "https://github.com/anomalyco/opencode".