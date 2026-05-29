# Coding Tools Integration Guide
# Enhanced version incorporating tool selection matrix, workflow templates, cross-tool integration, and Kilo skills

This document provides guidance on how to effectively use the integrated coding tools in the development workflow. It covers the usage of Aider, Codex, GitHub CLI, Kilo, OpenCode, and OpenHands, along with best practices for integrating these tools into your development process.

## Overview

The IT Department provides a suite of specialized coding tools designed to enhance productivity, code quality, and collaboration. These tools work together to provide a comprehensive development environment:

1. **Aider** - Pair programming terminal for collaborative editing and test-driven development
2. **Codex** - AI-powered code generation and completion
3. **GitHub CLI** - Command-line interface for GitHub repository management
4. **Kilo** - Native coding agent for scaffolding and automation
5. **OpenCode** - Type-aware code refinement with LSP awareness
6. **OpenHands** - Autonomous AI agent for long-running, multi-step tasks

## Tool-Specific Guidelines

### Aider
- **Location**: `/home/stockwolfy/.hermes/tools/aider/aider_manual.md`
- **Usage**:
  - Start Aider in your project directory: `aider`
  - Use for pair-programming style editing with AI assistance
  - Excellent for test-driven development (TDD) workflows
  - Can automatically generate tests based on function descriptions
- **Best Practices**:
  - Use Aider when you want real-time collaboration with AI
  - Combine with Git commits for tracking changes
  - Use for refactoring existing code with AI guidance

### Codex
- **Location**: `/home/stockwolfy/.hermes/tools/codex/codex_manual.md`
- **Usage**:
  - Invoke Codex for code generation from natural language descriptions
  - Excellent for boilerplate code, API clients, and standard implementations
  - Can be used via command line or integrated into editors
- **Best Practices**:
  - Provide clear, detailed prompts for better code generation
  - Review generated code for correctness and style
  - Use for prototyping and rapid implementation of well-defined components

### GitHub CLI
- **Location**: `/home/stockwolfy/.hermes/tools/github/github_manual.md`
- **Usage**:
  - `gh repo clone <repository>` - Clone repositories
  - `gh pr create` - Create pull requests
  - `gh issue list` - List issues
  - `gh workflow run` - Trigger GitHub Actions workflows
- **Best Practices**:
  - Use for all Git operations instead of raw git when possible
  - Automate repetitive GitHub tasks in scripts
  - Combine with your personal access token for authentication

### Kilo
- **Location**: `/home/stockwolfy/.hermes/tools/kilo/kilo_manual.md`
- **Usage**:
  - `kilo generate <component>` - Generate code scaffolding
  - `kilo transform <file>` - Apply transformations to existing code
  - `kilo run <script>` - Execute automation scripts
- **Best Practices**:
  - Use for project scaffolding and boilerplate generation
  - Create custom templates for your team's common patterns
  - Use for automating repetitive code modifications

### OpenCode
- **Location**: `/home/stockwolfy/.hermes/tools/opencode/encode_manual.md`
- **Usage**:
  - `opencode refine <file>` - Refine code with LSP awareness
  - `opencode format <directory>` - Format code according to project standards
  - `opencode check <file>` - Check for type errors and issues
- **Best Practices**:
  - Use for ensuring code quality and type safety
  - Integrate into pre-commit hooks for automatic checking
  - Use when working with statically typed languages or when type information is available

### OpenHands
- **Location**: `/home/stockwolfy/.hermes/tools/openhands/openhands_manual.md`
- **Usage**:
  - `openhands run <task>` - Execute autonomous multi-step tasks
  - `openhands agent <agent-type>` - Spawn specialized agents
  - `openhands monitor` - Monitor agent activities
- **Best Practices**:
  - Use for complex, multi-step tasks that require planning and execution
  - Excellent for refactoring large codebases or implementing features that span multiple files
  - Use when you need the AI to work autonomously over extended periods

## Integrated Workflow Examples

### Example 1: Feature Development
1. **Planning**: Create task in Plane
2. **Setup**: Create feature branch: `gh repo clone <repo> && git checkout -b feature/xxx`
3. **Scaffolding**: Use Kilo to generate initial files: `kilo generate api/user-service`
4. **Implementation**:
   - Use Codex to generate boilerplate: `codex generate "REST API endpoint for user creation"`
   - Use OpenCode to refine and format: `opencode refine user_service.py`
   - Use Aider for pair-programming style development and TDD
5. **Testing**: Write tests, then use Aider to improve them
6. **Review**: Use OpenCode to check for type errors and style issues
7. **Commit**: Use GitHub CLI to commit and push: `gh pr create`
8. **CI/CD**: GitHub Actions automatically builds, tests, and deploy
9. **Monitoring**: Observe in Grafana/Lange

### Example 2: Bug Fix
1. **Identify**: Find bug in Plane or from monitoring alerts
2. **Investigate**: Use OpenHands to analyze codebase: `openhands run "Find root cause of error X in service Y"`
3. **Fix**:
   - Use Aider to edit the problematic file with AI guidance
   - Use Codex to generate fix based on error description
   - Use OpenCode to ensure no regressions
4. **Test**: Write and run tests, verify with monitoring
5. **Commit**: Use GitHub CLI to create PR
6. **Deploy**: Automated via CI/CD

### Example 3: Refactoring
1. **Analysis**: Use OpenHands to identify code smelts: `openhands run "Identify technical debt in authentication module"`
2. **Plan**: Create refactoring plan in Plane
3. **Execution**:
   - Use OpenCode to safely refactor with type safety: `opencode refine auth_module/`
   - Use Kilo to apply automated transformations: `kilo transform auth_module/ --pattern "extract-service"`
   - Use Aider for complex manual refactoring with AI pair programming
4. **Verification**: Run tests, check for type errors, monitor performance
5. **Commit**: Use GitHub CLI to create PR
6. **Review**: Team reviews, then merge
7. **Deploy**: CI/CD pipeline deploys to staging, then production

## Best Practices for Tool Integration

### 1. Enhanced Tool Selection Matrix
|| Task Type | Best Tool(s) | Alternative Tools |
|-----------|--------------|--------------|-------------------|
| **Code Generation** | Codex (primary), OpenHands (exploration) | Aider (collaborative), Kilo (scaffolding) |
| **Code Refactoring** | Aider (detailed), OpenCode (structural) | OpenHands (exploration), Codex (simple) |
| **Scaffolding/Boilerplate** | Kilo (primary), Codex (rapid) | Aider (collaborative) |
| **Collaborative Editing** | Aider (primary), OpenHands (exploration) | N/A |
| **Autonomous Multi-step Tasks** | OpenHands (primary) | N/A |
| **Git/GitHub Operations** | GitHub CLI (primary) | Native git |
| **Code Quality/Type Checking** | OpenCode (primary) | Linters, compilers |
| **Test Generation** | Aider (primary), Codex (generation) | Test frameworks |
| **Architecture Design** | OpenCode (primary), Kilo (planning) | Codex (prototyping) |
| **Research & Exploration** | OpenHands (primary), Kilo (skill-based) | Codex (generation) |
| **Configuration & Setup** | Codex (generation), Aider (editing) | Manual editing |
| **Documentation** | Kilo (writing), Codex (generation) | Aider (editing), Manual writing |
| **Security Tasks** | Aider (implementation), OpenCode (review) | Specialized security tools |
| **Data Processing** | Codex (generation), Aider (implementation) | Specialized data tools |
| **API Design** | OpenCode (design), Aider (implementation) | Kilo (planning), Specialized API tools |
| **Infrastructure as Code** | OpenCode (design), Aider (implementation) | Terraform, CloudFormation, etc. |
| **Workflow Automation** | Kilo (design), Aider (implementation) | Specialized workflow tools |

### 2. Workflow Integration Templates
Standardized workflow templates for common tasks are available in the Workflow Templates document. These templates provide detailed guidance on tool usage for:
- Feature Development
- Bug Fix
- Security Update
- Refactoring
- Infrastructure as Code
- Data Pipeline Development
- Workflow Automation
- Documentation Development

Each template specifies which tools to use in which order, following the Tool Selection Matrix above.

### 3. Cross-Tool Integration
Enhanced integration between tools is achieved through:
- **MCP (Model Context Protocol) Servers**: Enable tools to call each other as services
- **Shared Context Mechanism**: Enables tools to share context and state to avoid redundant work
- **Unified Logging and Telemetry**: Creates a unified view of system activity across all tools
- **Unified Configuration Management**: Enables consistent configuration across all tools
- **Shared Authentication and Authorization**: Enables seamless authentication across tools

See the Cross-Tool Integration document for detailed recommendations.

### 4. Kilo Skills
Kilo's skill system enables domain-specific workflows and specialized agent modes.
Available skills for agent tasks include:
- Security Policy Writing Skill
- API Design Skill
- Reliability Engineering Skill
- Data Pipeline Design Skill
- Workflow Automation Skill
- Infrastructure as Code Skill
- User Experience Design Skill
- Documentation Writing Skill
- Performance Optimization Skill
- Incident Response Skill

See the Kilo Skills for Agents document for detailed skill specifications and usage guidelines.

### 5. Enhanced Workflow Integration
- **Pre-commit**: Use OpenCode for type checking and formatting, Codex for generating commit templates
- **Commit Messages**: Use GitHub CLI to create consistent PR templates, Codex for generating descriptive messages
- **Code Reviews**: Use OpenCode to check for issues before review, Aider for collaborative review
- **Testing**: Use Aider for TDD and test generation, Codex for generating test cases
- **Documentation**: Use Kilo for writing documentation, Codex for generating initial drafts, Aider for refinement
- **Architecture Review**: Use OpenCode for structural review, Kilo for planning feedback
- **Research Integration**: Use OpenHands for gathering information, Codex for generating summaries
- **Security Review**: Use Aider for implementing security fixes, OpenCode for architectural security review

## Tool Installation and Configuration

### Aider
- Already installed and configured
- Configuration: `~/.aider.conf`
- Model: Configured to use the local Nemotron 3 Super 120B

### Codex
- Already installed and configured
- Configuration: `~/.codex/config`
- Model: Configured to use the local Nemotron 3 Super 120B

### GitHub CLI
- Already installed and configured
- Authentication: Using PAT stored in secure vault
- Configuration: `~/.config/gh`

### Kilo
- Already installed and configured
- Configuration: `~/.kilo/config`
- Templates: Stored in `~/.kilo/templates/`

### OpenCode
- Already installed and configured
- Configuration: `~/.opencode/config`
- LSP Servers: Configured for supported languages

### OpenHands
- Already installed and configured
- Configuration: `~/.openhands/config`
- Agent Types: Specialized agents for different tasks

## Troubleshooting

### Common Issues
1. **Tool Not Found**: Ensure PATH includes `~/.hermes/tools/*/bin`
2. **Authentication Issues**: Verify GitHub token is valid and not expired
3. **Model Access Issues**: Check that the local inference server is running at `http://127.0.0.1:8123/v1`
4. **Configuration Errors**: Check tool-specific config files for syntax errors
5. **Performance Issues**: Monitor CPU/Memory usage; consider using less intensive tools for simple tasks

### Specific Tool Issues
- **Aider**: If slow, check context size; consider breaking large files into smaller parts
- **Codex**: If generating incorrect code, refine prompts with more specific examples
- **GitHub CLI**: If authentication fails, re-authenticate with `gh auth login`
- **Kilo**: If transformations fail, check template syntax and file permissions
- **OpenCode**: If LSP errors occur, ensure language server is installed and configured
- **OpenHands**: If tasks get stuck, check logs in `~/.openhands/logs/`

## Maintenance and Updates

### Regular Updates
- Check for updates to each tool monthly
- Update configurations when upgrading to new versions
- Test new versions in isolation before adopting team-wide

### Configuration Management
- Keep tool configurations in version control (consider a `~/.hermes/tools-config/` repo)
- Document any non-standard configurations
- Share useful configurations and templates with the team
- Share useful Kilo templates, OpenHands agent configurations, Codex prompt patterns, and Aider configuration profiles

### Template and Script Sharing
- Share Kilo templates in a shared directory
- Share OpenHands agent configurations for common tasks
- Share useful Codex prompt patterns
- Share Aider configuration profiles for different project types

## Enhanced Integration with Agent Roles
Each agent should follow tool usage guidelines based on their role:

### AI Team (SATI, AI Engineer, Automation Engineer, Data Engineer)
- **Research**: OpenHands
- **Design/Planning**: Kilo, Codex (prototyping)
- **Generation**: Codex (boilerplate, templates)
- **Implementation**: Aider (detailed implementation)
- **Review**: OpenCode (architecture/type safety), Aider (code review)
- **Documentation**: Kilo (writing), Codex (generation), Aider (refinement)

### Development Team (KEYMAKER, FULL-STACK ENGINEER, DEVOPS ENGINEER)
- **Research**: OpenHands
- **Design/Planning**: Kilo, Codex (prototyping)
- **Generation**: Codex (boilerplate, templates)
- **Implementation**: Aider (detailed implementation)
- **Review**: OpenCode (architecture/type safety), Aider (code review)
- **Documentation**: Kilo (writing), Codex (generation), Aider (refinement)
- **Deployment**: GitHub CLI, CI/CD integrations

### MOAT Team (LOCK, SECURITY SPECIALIST, INFRA SPECIALIST, SECURITY AUTOMATION ENGINEER)
- **Research**: OpenHands
- **Design/Planning**: Kilo, Codex (prototyping)
- **Generation**: Codex (boilerplate, security templates)
- **Implementation**: Aider (detailed implementation)
- **Review**: OpenCode (architecture/type safety), Aider (code review)
- **Documentation**: Kilo (writing), Codex (generation), Aider (refinement)
- **Security Testing**: Specialized tools + Aider

### NETWORK TEAM (TRAINMAN, API ENGINEER, INTEGRATION ENGINEER)
- **Research**: OpenHands
- **Design/Planning**: Kilo, Codex (prototyping)
- **Generation**: Codex (boilerplate, API templates)
- **Implementation**: Aider (detailed implementation)
- **Review**: OpenCode (architecture/type safety), Aider (code review)
- **Documentation**: Kilo (writing), Codex (generation), Aider (refinement)
- **Network Testing**: Specialized tools + Aider

### OPERATIONS TEAM (RAMA, RELEASE ENGINEER, RELIABILITY ENGINEER, SRE SPECIALIST)
- **Research**: OpenHands
- **Design/Planning**: Kilo, Codex (prototyping)
- **Generation**: Codex (boilerplate, reliability templates)
- **Implementation**: Aider (detailed implementation)
- **Review**: OpenCode (architecture/type safety), Aider (code review)
- **Documentation**: Kilo (writing), Codex (generation), Aider (refinement)
- **Reliability Testing**: Specialized tools + Aider

### SUPPORT TEAM (HAMANN, TECHNICAL WRITER, UX RESEARCHER)
- **Research**: OpenHands
- **Design/Planning**: Kilo, Codex (prototyping)
- **Generation**: Codex (boilerplate, documentation templates)
- **Implementation**: Aider (detailed implementation)
- **Review**: OpenCode (architecture/type safety), Aider (code review)
- **Documentation**: Kilo (writing), Codex (generation), Aider (refinement)
- **UX Testing**: Specialized tools + Aider

## Conclusion

By integrating these coding tools into your workflow, you can significantly increase development speed, improve code quality, and reduce cognitive load. The key is to understand the strengths of each tool and use them in combination according to the task at hand.

Remember that these tools are designed to augment, not replace, your expertise. Always review and validate AI-generated or AI-assisted code, and use your judgment to select the appropriate tool for each situation.

With proper integration, these tools form a powerful development environment that supports everything from rapid prototyping to enterprise-grade software development, all while maintaining high standards of quality and reliability.