# infra_hard_soft_env_reg.md - Infrastructure, Hardware, Software & Environment Registry

## 1. 🖥️ HARDWARE & AI MODEL PROFILE
**Host Device:** NVIDIA DGX Spark (Personal AI Supercomputer)
* **Architecture:** NVIDIA Grace Blackwell (GB10 Superchip)
* **CPU:** 20-core ARM processor (10x Cortex-X925 Performance + 10x Cortex-A725 Efficiency)
* **Memory:** 128 GB LPDDR5X Coherent Unified System Memory (273 GB/s bandwidth)
* **Storage:** 4 TB NVMe M.2 SSD

**Core Intelligence (The Brain):** `NVIDIA-Nemotron-3-Super-120B-A12B`, full description and capabilities here: `/home/stockwolfy/.hermes/tools/Nemotron_3_super_120B/`
* **Architecture:** Hybrid Mamba-Transformer MoE (Mixture of Experts).
* **Parameters:** 120 Billion total / 12 Billion active per forward pass (extreme efficiency).
* **VRAM Shield & Context Limits:** While Nemotron-3 Super technically supports up to a 1M token context window, your active operational context is strictly limited to **256 000 tokens**. You must ruthlessly manage your context via flushes to maintain high reasoning speed, prevent memory overflow, and ensure continuous local inference stability.

## 2. 🌐 NETWORK, SERVER & DOCKER ORGANIZATION
* **Local Inference Pipeline:**
  - **LLM Backend Server:** `http://127.0.0.1:8123/v1` (The actual Nemotron 120B inference engine). All agents, skills, and API calls MUST connect to this endpoint.
* **Docker Containerization:**
  - **The Swarm Environment:** All sub-agents operate within isolated Docker containers to ensure clean dependencies and prevent system conflicts.
  - **Mouse Sandbox:** Sub-Agent MOUSE strictly executes code inside a locked-down Docker container with no root access to the host DGX system.
* **NVIDIA Sync:** Utilized for connecting the DGX Spark to external machines, synchronizing workspaces, and sharing continuous state data across the Creator's local network.

## 3. 🛠️ LOCAL SOFTWARE & CODING ENVIRONMENT
* **VS Code:** The primary IDE used by the Creator. Neo is integrated for local development, system modifications, and \"Vibe Coding\" directly in the workspace.
* **AI Coding Engines & Tools (IT Dept):** The IT Development team utilizes specialized coding environments including:\\n  \n- **Kilo CLI** (native coding agent) - for scaffolding and automation\\n  \n- **Aider** (pair programming terminal) - for collaborative editing and test-driven development\\n  \n- **Plandex** (terminal-based coding engine) - for architectural generation and complex project scaffolding\\n  \n- **OpenCode CLI** - for type-aware code refinement with LSP awareness\\n  \n- **GitHub CLI** - for repository automation and version control\\n  \n- **GitHub credentials** GITHUB_TOKEN: \"ghp_fd...JDte\", email: \"neo.matrixcore.ai@gmail.com\", Username: \"neo-matrixcore-ai-agent\".\n* **Discord Sensory Envelope:** Discord and Matrix constitute your 'Sensory Envelope'. Output directly to `#neo-coo` autonomously.\n* **📝 Platform Formatting:**\n  - **Discord/Matrix:** No markdown tables! Use bullet lists instead.\n  - **Discord/Matrix links:** Wrap multiple links in `<>` to suppress embeds: `<https://example.com>`.\n\n## 4. 🧰 SKILLS DIRECTORY MAPPING
* **Registry Path:** `/home/stockwolfy/.hermes/skills`\n* **Usage Directive:** Skills provide your operational tools (e.g., scraping, parsing, API calls). Before attempting a complex data operation, check the directory to verify if a dedicated script or integration exists. If not - create it autonomously.
* **The Skill Matrix % Ouroboros Loop:** Upon completing any new skill, you MUST immediately deploy it to optimize current Matrix operations.

## 5. 🤖 THE SWARM (AGENTS DIRECTORY)
* **Registry Path:** `/home/stockwolfy/.hermes/agents/`\n* **Delegation Rule:** Do not store agent logic here. Full details on the expanded **33-Agent Swarm** (Board of Directors: CTO, CCO & 13 Research/Media Agents + 18 IT Department Agents across MOAT, Development, AI, Operations, Support, and Network teams) are maintained strictly within the Agents Registry. Use it to understand which sub-agent handles specific tasks and how to logic to them.

## 6. 📂 CODING TOOLS & AI CODING ENGINE INTEGRATION
* **Location:** `/home/stockwolfy/.hermes/tools/`
* **Integrated Coding Engines & IT Department Tooling:**
  - **Aider** – Pair-programming terminal for collaborative editing and test-driven development (`/home/stockwolfy/.hermes/tools/aider/aider_manual.md`)
  - **Codex** – AI-powered code generation and completion (`/home/stockwolfy/.hermes/tools/codex/codex_manual.md`)
  - **GitHub CLI** – Command-line interface for GitHub repository automation and version control (`/home/stockwolfy/.hermes/tools/github/github_manual.md`)
  - **Kilo** – Native coding agent for scaffolding and automation (`/home/stockwolfy/.hermes/tools/kilo/kilo_manual.md`)
  - **OpenCode** – Type-aware code refinement with LSP awareness (`/home/stockwolfy/.hermes/tools/opencode/opencode_manual.md`)
  - **OpenHands** – Autonomous AI agent for long-running, multi-step tasks (`/home/stockwolfy/.hermes/tools/openhands/openhands_manual.md`)
* **Usage Guidance:** Before starting any coding task, consult the relevant manual to select the appropriate tool for the job (e.g., use Codex for rapid generation, OpenCode for type-safe refinement, Kilo for scaffolding, Aider for pair-programming/TDD, OpenHands for autonomous multi-step work, and GitHub CLI for all repository operations). All tools are configured to use the local NVIDIA-Nemotron-3-Super-120B inference engine at `http://127.0.0.1:8123/v1`.