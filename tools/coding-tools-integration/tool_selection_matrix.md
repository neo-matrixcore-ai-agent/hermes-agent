# TOOL SELECTION MATRIX
# Standard guide for when to use each tool in the Athena ecosystem
# This matrix should be referenced in each agent's documentation under a "Tool Usage Guidelines" section

## Tool Overview

### Codex
**Best for**: Rapid code generation, boilerplate creation, simple edits, API scaffolding
**Key Features**:
- Natural language to code translation
- Excellent for scaffolding and boilerplate
- Fast iterations for simple modifications
- Strong at generating tests, documentation, and configuration files
- Good for language-agnostic code snippets
**Ideal for**: Prototyping, boilerplate generation, simple API endpoints, test creation, configuration files

### Aider
**Best for**: Precise, file-by-file editing, refactoring, test-driven development
**Key Features**:
- Inline code changes with diff review
- Test integration (`--test` flag)
- Read-only context injection (`--read`)
- Auto-commits prevention (manual control)
- Specialized coder modes (architect, editblock, etc.)
- Strong git integration
**Ideal for**: Implementation, detailed coding, bug fixes, refactoring, test-driven development

### OpenCode
**Best for**: Architectural refactoring, LSP-aware code manipulation, large-scale structural changes
**Key Features**:
- LSP (Language Server Protocol) integration for type-aware refactoring
- Multi-file coordinated changes
- Agent-based architecture (KEYMAKER, RAMA modes)
- Context compaction for long sessions
- Direct connection to local LLM
**Ideal for**: Architecture design, refactoring, structural changes, type-safe modifications

### OpenHands
**Best for**: Research, data gathering, exploration, initial prototyping
**Key Features**:
- Web browsing and information gathering
- Agent creation for specialized tasks
- Session management and branching
- MCP (Model Context Protocol) integration for external tools
- Strong for data collection and analysis
**Ideal for**: Research, exploration, data collection, prototyping, knowledge synthesis

### Kilo
**Best for**: Agent-based workflow switching, skill utilization, rapid prototyping
**Key Features**:
- Multiple agent modes (Architect, Ask, Debug, etc.)
- Skills system for domain-specific workflows
- Slash commands for quick actions
- Chat-like interface
- Good for switching between different mental models
**Ideal for**: Planning, exploration, skill-based tasks, rapid prototyping, workflow design

### GitHub CLI
**Best for**: Version control, collaboration, CI/CD integration
**Key Features**:
- Repository management
- Pull request creation and management
- Issue tracking
- Release management
- Direct integration with all coding tools
**Ideal for**: All code changes require git commit/push/PR workflow

## Tool Selection Guidelines by Task Type

### Code Generation
- **First Choice**: Codex (for rapid boilerplate and scaffolding)
- **Second Choice**: Aider (for more complex generation with context)
- **Third Choice**: Kilo (for skill-based generation)

### Code Editing / Refactoring
- **First Choice**: Aider (for precise, file-by-file changes)
- **Second Choice**: OpenCode (for architectural or structural changes)
- **Third Choice**: Codex (for simple edits or pattern-based changes)

### Architecture Design
- **First Choice**: OpenCode (for LSP-aware, type-safe architectural changes)
- **Second Choice**: Codex (for rapid prototyping of architectural concepts)
- **Third Choice**: Kilo (for architectural planning using specialized modes)

### Research and Exploration
- **First Choice**: OpenHands (for web browsing, information gathering, agent creation)
- **Second Choice**: Kilo (for skill-based research and exploration)
- **Third Choice**: Codex (for generating research summaries or documentation)

### Testing and Quality Assurance
- **First Choice**: Aider (with `--test` flag for test-driven development)
- **Second Choice**: Codex (for generating test cases and test data)
- **Third Choice**: Kilo (for skill-based testing approaches)

### Configuration and Setup
- **First Choice**: Codex (for generating configuration files, setup scripts)
- **Second Choice**: Aider (for editing complex configuration files)
- **Third Choice**: OpenCode (for structural configuration changes)

## Workflow Integration Pattern
For most development tasks, follow this pattern:
1. **Research**: OpenHands → Gather information, explore solutions
2. **Design**: Kilo + Codex → Plan approach, create prototypes
3. **Generate**: Codex → Create boilerplate, scaffolding, configuration files
4. **Implement**: Aider → Make precise, test-driven implementation
5. **Review**: OpenCode → Verify architectural integrity, type safety
6. **Deploy**: GitHub → Commit, push, create pull request

## Agent-Specific Guidance
Each agent should include a "Tool Usage Guidelines" section in their documentation that references this matrix and specifies:
1. Their primary tools for common tasks
2. Their preferred workflow patterns
3. Any special considerations for their role