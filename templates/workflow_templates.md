# STANDARDIZED WORKFLOW TEMPLATES
# Pre-defined workflows for common tasks in the Athena ecosystem
# These templates reference the Tool Selection Matrix and should be adapted for specific use cases

## WORKFLOW TEMPLATE: FEATURE DEVELOPMENT

### Purpose
Develop a new feature from requirements to implementation.

### Workflow Steps
1. **Research** (Explore & Gather)
   - Tool: OpenHands
   - Actions: Research similar implementations, gather requirements, investigate existing solutions
   - Output: Research notes, requirement documents, feasibility analysis

2. **Design** (Plan & Prototype)
   - Tools: Kilo, Codex
   - Actions: 
     - Use Kilo for architectural planning (Architect mode)
     - Use Codex to generate prototypes and initial designs
   - Output: Design documents, interface specifications, prototype code

3. **Generate** (Scaffold & Bootstrap)
   - Tool: Codex
   - Actions: Generate boilerplate code, project structure, configuration files
   - Output: Basic project structure, API skeletons, configuration templates

4. **Implement** (Build & Test)
   - Tool: Aider
   - Actions: Implement feature using test-driven development, make iterative improvements
   - Output: Complete feature implementation, unit tests, integration tests

5. **Review** (Validate & Refine)
   - Tool: OpenCode
   - Actions: Review architectural integrity, check type safety, suggest improvements
   - Output: Review comments, refactored code if needed

6. **Document** (Explain & Share)
   - Tools: Kilo (Documentation mode), Codex (for generating docs)
   - Actions: Create user guides, API documentation, release notes
   - Output: Documentation for the feature

7. **Version Control** (Commit & Share)
   - Tool: GitHub CLI
   - Actions: Commit changes, create pull request, manage release
   - Output: Git commit, pull request, tagged release

### Expected Outputs
- Functional feature implementation
- Comprehensive test suite
- User and API documentation
- Git commit with [ID: AGENT_PREFIX] prefix
- Pull request for team review

### Agent Adaptation
Each agent should adapt this workflow to their specific role:
- AI Team: Focus on ML model features, data pipeline features
- Development Team: Focus on application features, user-facing functionality
- MOAT Team: Focus on security features, infrastructure features
- Network Team: Focus on API features, integration features
- Operations Team: Focus on deployment features, monitoring features
- Support Team: Focus on documentation features, user experience features

## WORKFLOW TEMPLATE: BUG FIX

### Purpose
Identify, fix, and verify a bug in existing code.

### Workflow Steps
1. **Reproduce** (Understand & Reproduce)
   - Tool: OpenHands (for research), Aider (for exploration)
   - Actions: Reproduce the bug, understand its scope and impact
   - Output: Bug description, reproduction steps, impact assessment

2. **Diagnose** (Analyze & Locate)
   - Tools: Aider (for code exploration), OpenHands (for research on similar issues)
   - Actions: Analyze code to locate the bug, understand root cause
   - Output: Diagnosis, location of bug in codebase

3. **Fix** (Implement & Test)
   - Tool: Aider
   - Actions: Implement fix using test-driven development, create regression tests
   - Output: Fixed code, regression tests to prevent recurrence

4. **Verify** (Confirm & Validate)
   - Tools: Aider (with --test), OpenCode (for architectural review)
   - Actions: Verify fix works and doesn't break anything else
   - Output: Confirmation of fix, validation of no regressions

5. **Document** (Explain & Inform)
   - Tools: Kilo, Codex
   - Actions: Document the bug fix, update relevant documentation
   - Output: Documentation update, release notes entry

6. **Version Control** (Commit & Share)
   - Tool: GitHub CLI
   - Actions: Commit fix, create pull request if needed
   - Output: Git commit with [ID: AGENT_PREFIX] prefix

### Expected Outputs
- Fixed code with regression test
- Documentation of the fix
- Git commit

### Agent Adaptation
Each agent should focus on bugs in their domain:
- AI Team: ML model bugs, data pipeline bugs
- Development Team: Application logic bugs
- MOAT Team: Security vulnerabilities, infrastructure bugs
- Network Team: API bugs, integration issues
- Operations Team: Deployment bugs, monitoring failures
- Support Team: Documentation errors, user guide issues

## WORKFLOW TEMPLATE: SECURITY UPDATE

### Purpose
Implement security patches, updates, or enhancements.

### Workflow Steps
1. **Assess** (Identify & Prioritize)
   - Tool: OpenHands (for threat research), HAMANN/UX (for impact assessment)
   - Actions: Identify security issue, assess risk and impact, prioritize fix
   - Output: Security assessment, risk level, priority level

2. **Research** (Learn & Plan)
   - Tool: OpenHands
   - Actions: Research similar vulnerabilities, learn about fix strategies
   - Output: Research on vulnerability, potential fix approaches

3. **Design** (Plan Secure Solution)
   - Tools: Kilo (Security mode), Codex (for secure templates)
   - Actions: Design secure solution, consider defense in depth
   - Output: Security design, threat model, mitigation strategy

4. **Implement** (Apply & Secure)
   - Tool: Aider
   - Actions: Implement security fix, add security checks and validations
   - Output: Secure implementation, security tests

5. **Validate** (Test & Confirm)
   - Tools: Aider (with security tests), OpenCode (for architectural review)
   - Actions: Validate fix with security tests, ensure no new vulnerabilities
   - Output: Validation of security fix, security test results

6. **Document** (Inform & Guide)
   - Tools: Kilo, Codex
   - Actions: Document the security update, create security bulletin
   - Output: Security documentation, user guidance

7. **Version Control** (Commit & Share)
   - Tool: GitHub CLI
   - Actions: Commit security update, create pull request if needed
   - Output: Git commit with [ID: AGENT_PREFIX] prefix

### Expected Outputs
- Secure implementation with security tests
- Security documentation/update
- Git commit

### Agent Adaptation
Each agent should handle security updates in their domain:
- AI Team: Secure ML models, protect data pipelines
- Development Team: Secure application code, fix auth issues
- MOAT Team: Core security infrastructure, vulnerability patches
- Network Team: Secure APIs, fix integration vulnerabilities
- Operations Team: Secure deployment pipelines, monitoring
- Support Team: Update security documentation, user guides

## WORKFLOW TEMPLATE: REFACTORING

### Purpose
Improve existing code structure without changing functionality.

### Workflow Steps
1. **Analyze** (Understand & Plan)
   - Tools: OpenCode (for structure), OpenHands (for research on patterns)
   - Actions: Analyze code structure, identify areas for improvement
   - Output: Analysis report, refactoring plan

2. **Design** (Plan Refactor)
   - Tools: Kilo (Architect mode), OpenCode (for structural planning)
   - Actions: Design refactored structure, plan implementation approach
   - Output: Refactoring design, interface definitions

3. **Refactor** (Implement & Test)
   - Tools: OpenCode (for structural changes), Aider (for detailed changes)
   - Actions: Implement refactoring, ensure tests still pass
   - Output: Refactored code, updated tests

4. **Validate** (Confirm & Validate)
   - Tools: Aider (with --test), OpenCode (for architectural review)
   - Actions: Validate refactoring maintains functionality and improves structure
   - Output: Validation of refactoring, performance comparison if applicable

5. **Document** (Explain & Update)
   - Tools: Kilo, Codex
   - Actions: Document changes, update architecture docs if needed
   - Output: Documentation update, architecture diagram updates if applicable

6. **Version Control** (Commit & Share)
   - Tool: GitHub CLI
   - Actions: Commit refactoring, create pull request if needed
   - Output: Git commit with [ID: AGENT_PREFIX] prefix

### Expected Outputs
- Refactored code with improved structure
- Updated tests (if needed)
- Documentation of changes
- Git commit

### Agent Adaptation
Each agent should focus on refactoring in their domain:
- AI Team: Refactor ML pipelines, data processing code
- Development Team: Refactor application architecture
- MOAT Team: Refactor security infrastructure
- Network Team: Refactor API structure, integration code
- Operations Team: Refactor deployment scripts, monitoring setup
- Support Team: Refactor documentation structure, templates

## Creating Agent-Specific Workflow Documentation
Each agent's documentation should include a "Workflow Guidelines" section that:
1. References this document
2. Specifies which workflow templates are most relevant to their role
3. Provides examples of how they would adapt the workflows for their specific tasks
4. Includes any special considerations or variations they use

Example for a Developer Agent:
"Workflow Guidelines
This agent primarily uses the Feature Development and Bug Fix workflow templates, adapted as follows:
- For feature development: Emphasize the Design phase using Kilo Architect mode for UI/UX planning
- For bug fixes: Focus on reproducible unit tests in the Diagnose phase
- See the Tool Selection Matrix for tool-specific guidance"