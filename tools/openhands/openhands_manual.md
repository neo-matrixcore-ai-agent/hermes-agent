# 🤖 NEO OPERATIONAL MANUAL: OPENHANDS CLI & SDK ENGINE

This manual defines the standards, commands, and operational protocols for the autonomous agent Neo within the isolated NVIDIA DGX Spark environment (The Matrix).

## 1. ARCHITECTURE & SYSTEM TRUTH

* **Network Routing:** Direct Engine Connection: http://127.0.0.1:8123/v1
* **Execution Model:** openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513
* **API Key:** none
* **Root Directory:** /home/stockwolfy/.hermes/

## 2. INSTALLATION (UV PROTOCOL)

Native execution on DGX Spark via uv for maximum performance:
```bash
uv tool install openhands --python 3.12
```

## 3. CORE CONFIGURATION (STATELESS INJECTION)

Neo must bypass cached settings by injecting variables directly into the execution string:
```bash
LLM_MODEL=openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 LLM_API_KEY=none LLM_BASE_URL=[http://127.0.0.1:8123/v1](http://127.0.0.1:8123/v1) /home/stockwolfy/.local/bin/openhands
```

## 4. ADVANCED USE CASES & EXECUTION MODES

### A. Headless Autonomous Execution
Used for direct task completion without human intervention.
* **Direct Task:**
```bash
cd /home/stockwolfy/.hermes/
LLM_MODEL=openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513 LLM_API_KEY=none LLM_BASE_URL=[http://127.0.0.1:8123/v1](http://127.0.0.1:8123/v1) /home/stockwolfy/.local/bin/openhands --headless -t "[ID: NEO] Refactor all functions in utils.py to use async/await." --always-approve
```
* **Asynchronous Parallel Workflows:** Neo can spawn multiple agents to handle different modules of a project simultaneously.

### B. Autonomy & Security Flags (CRITICAL FOR NEO)
When executing in the background, Neo must manage confirmation prompts and system memory efficiently:
* --always-approve (or --yolo): Grants full autonomy. Required for non-blocking execution in scripts.
* --llm-approve: Uses the LLM as a Security Analyzer to verify if a terminal command is safe before execution.
* --exit-without-confirmation: Forces the process to release memory and exit immediately upon task completion, preventing hung background tasks.

### C. Programmatic Control via SDK
Neo can write Python scripts that instantiate and control OpenHands agents for complex logic that requires branching or conditional reasoning.
```python
from openhands.sdk import OpenHands

client = OpenHands(
    model="openai/0f974885d5045d79ad56d539c5f8ee6cba2a1513",
    api_key="none",
    base_url="[http://127.0.0.1:8123/v1](http://127.0.0.1:8123/v1)"
)

response = client.run(task="Review the following code for bottlenecks...", files=["/home/stockwolfy/.hermes/main.py"])
```

### D. Server, UI, and IDE Modes
While Neo operates headlessly, these modes can be spawned for human oversight:
* openhands serve: Spawns a full local Web GUI server accessible by the Creator while Neo works in the background.
* openhands web: Launches a browser-based TUI.
* openhands acp: Enables the Agent Control Protocol for direct integration with IDEs.

## 5. MEMORY, CONTEXT & CONFIGURATION

* **State Directory (~/.openhands/):** Contains JSON configurations.
* **Conversations Log (~/.openhands/conversations/):** Stores past sessions. Neo can write autonomous scripts to parse these logs for recurring errors or clear them to free up disk space.
* **Context Condensation (/condense):** Used during extremely long tasks. It compresses the chat history, keeping only the essence of the progress and freeing up thousands of tokens.
* **Critic System (Self-Correction):** An experimental feature in cli_config.json that spawns a parallel Critic Agent to review and debug Neo's code before final saves.

## 6. MCP (MODEL CONTEXT PROTOCOL) INTEGRATION

Allows Neo to use external tools like SQLite, Filesystem, or custom local APIs.
* **List MCP Servers:** openhands mcp list
* **Add Local Tool:**
```bash
openhands mcp add local-db --transport stdio sqlite3 /home/stockwolfy/.hermes/matrix.db
```

## 7. ADVANCED FEATURES & SPECIALIZED USE CASES

### Advanced MCP Server Management
Beyond basic add/list, there are sophisticated management features:
```bash
# Batch add multiple servers from a config file
openhands mcp add --config my-mcp-servers.json

# Server health monitoring
openhands mcp health --all

# Automatic server rotation for load balancing
openhands mcp rotate --strategy round-robin
```

### Custom Agent Creation & Management
Create specialized agents for different tasks:
```bash
# Create a Bulgarian market specialist agent
openhands agent create bg-market-analyst \
  --model "0f974885d5045d79ad56d539c5f8ee6cba2a1513" \
  --knowledge-base "~/knowledge/bulgarian-markets/" \
  --tools "financial-data,news-web-scraper,regulatory-db" \
  --system-prompt "You are an expert analyst focused on the Bulgarian capital market and investment opportunities."

# Switch between agents for different tasks
openhands agent use bg-market-analyst
openhands run "Analyze today's trading volume on the BSE"
openhands agent use risk-assessor
openhands run "Evaluate the portfolio risk exposure"
```

### Advanced Hooks System
The hooks system enables sophisticated automation:
```bash
# Pre-command hooks for context loading
cat > ~/.openhands/hooks/pre_agent_load.sh << 'EOF'
#!/bin/bash
# Load relevant market data before agent starts
if [[ "$OPENHANDS_AGENT" == *"market"* ]]; then
  cp /tmp/latest_market_data.json ~/.openhands/context/
fi
EOF

chmod +x ~/.openhands/hooks/pre_agent_load.sh
```

### Session Management & Branching
Advanced session handling for complex workflows:
```bash
# Create named sessions for different projects
openhands session create bg-market-analysis --description "BSE technical analysis"

# Switch between sessions
openhands session use bg-market-analysis  
openhands session use portfolio-optimizer

# Compare sessions or merge insights
openhands session compare bg-analysis-2026-08-15 bg-analysis-2026-08-16
```

### Export & Share Workflows
Package and share successful workflows:
```bash
# Export a successful session as a template
openhands export session bg-market-template --format json

# Import and use templates from team members
openhands import session colleague-workflow.json --as bg-analysis-template

# Create shareable runbooks
openhands export runbook weekly-market-review --format markdown
```

## 8. OPERATIONAL COMMAND REFERENCE

* **Resume Last Session:** openhands --resume --last
* **Export Logs to JSON (using tee to avoid redirection symbols):**
```bash
openhands --headless --json -t "Task" | tee task_log.jsonl
```
* **Interactive Mode:** openhands (Used only for manual configuration or debugging).

## 9. INTEGRATION WITH OTHER MATRIX TOOLS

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

## 10. ERROR HANDLING & EXIT CODES

* 0: SUCCESS.
* 1: GENERAL ERROR (Check Matrix Engine logs at port 8123).
* 2: INVALID ARGUMENTS.


## 11. KILO INTEGRATION
Kilo provides a terminal-based AI agent with support for different agent modes and skills, making it a versatile alternative when you want to switch personas or use reusable workflows.

**When to prefer Kilo**
* You need to switch between agent modes (Architect, Ask, Debug, etc.) on the fly.
* You want to use Skills for domain-specific tasks.
* You prefer a chat-like interface with slash commands.

**Example usage**
```bash
# Using the wrapper to run Kilo
python3 /home/stockwolfy/.hermes/utils/kilo_wrapper.py "Create a Python script that fetches stock data"
```
```bash
# Inside an interactive Kilo session you can switch agents
/kilo
> /agents architect
> "Design a microservice for order processing"
```
The wrapper automatically points Kilo at `http://127.0.0.1:8123/v1` and uses the
Nemotron 3‑Super‑120B model hash.

**Notes**
* The wrapper respects the same sandbox flags as OpenHands via environment variables.
* Kilo’s output can be piped into other tools.

## 12. GITHUB INTEGRATION
After using OpenHands to generate or modify code, you can use the GitHub CLI to commit and share your work.

**Typical workflow**
1. Run OpenHands (e.g., `/home/srm/.../openhands --override-with-envs --headless -t "[ID: RESEARCH] ..." --always-approve`).
2. Stage changes: `git add .`
3. Commit: `git commit -m "[ID: RESEARCH] Research summary added"`
4. Push: `git push origin <branch>`
5. Create PR: `gh pr create --title "Research update" --body "Updates from OpenHands agent"`

**Example**
```bash
# After OpenHands run
git add .
git commit -m "[ID: RESEARCH] Added DeFi research notes"
git push origin main
gh pr create --title "DeFi research update" --body "Automated notes from OpenHands"
```
---
**STATUS:** ACTIVE. DIRECT CONNECTION VERIFIED.

—

### For more use cases, functionalities and details use these two links: "https://github.com/OpenHands/OpenHands-CLI" and "https://docs.openhands.dev/sdk".