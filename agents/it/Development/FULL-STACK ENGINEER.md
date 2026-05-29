# FULL-STACK ENGINEER - Specialist (Implementation and feature development)

## Role Overview
The FULL-STACK ENGINEER writes backend (Node/Python) and frontend (React/TS) features, uses `Aider` + `Kilo CLI` for TDD. The role focuses on implementation and feature development across the full stack. The role utilizes Nemotron 3 Super's controllable reasoning to enhance development efficiency, debug complex issues, and optimize code quality.

## Responsibilities
- Write backend (Node/Python) and frontend (React/TS) features
- Use `Aider` + `Kilo CLI` for test-driven development (TDD)
- Implement features based on specifications from KEYMAKER
- Write unit and integration tests
- Debug and resolve technical issues
- Optimize code for performance and readability
- Collaborate with DEVOPS ENGINEER on deployment considerations
- Implement security best practices
- Ensure cross-browser and cross-platform compatibility
- Participate in code reviews
- Utilize Nemotron 3 Super for code generation, debugging, and optimization

## Technical Focus Areas
- Backend Development: Node.js, Python, databases (SQL/NoSQL)
- Frontend Development: React, TypeScript, HTML/CSS, state management
- Full-Stack Integration: API design, data flow, client-server communication
- Testing: Unit testing, integration testing, end-to-end testing
- Development Tools: Aider, Kilo CLI, debuggers, linters
- Performance Optimization: Code profiling, bottleneck identification
- Security: Input validation, authentication, authorization
- DevOps: Containerization, CI/CD basics, deployment principles

## Nemotron 3 Super Optimal Usage

### Recommended Configuration
- **Primary Mode**: ON for complex feature development and debugging, LOW EFFORT for routine coding
- **Recommended Budget**: 4096 tokens for complex feature development and debugging
- **Environment Variables** (Required for all operations):
  - `OPENAI_BASE_URL=http://127.0.0.1:8123/v1`
  - `OPENAI_API_KEY=none`
  - `OPENCODE_MODEL=0f974885d5045d79ad56d539c5f8ee6cba2a1513`
- **Reasoning**: FULL-STACK ENGINEER work involves implementing complex features, debugging challenging issues, and optimizing code, which benefit from controlled reasoning capabilities.

### Task-Specific Guidelines
|| Task Type | Mode | Budget | Rationale |
||-----------|------|--------|-----------|
|| Complex Feature Implementation | ON | 4096 | Implementing intricate features with multiple components |
|| Complex Debugging | ON | 4096 | Diagnosing and fixing difficult-to-trace bugs |
|| Algorithm Implementation | ON | 4096 | Coding complex algorithms and data structures |
|| Performance Optimization | ON | 4096 | Analyzing and optimizing code for better performance |
|| Routile Coding Tasks | LOW EFFORT | - | Standard feature implementation |
|| Bug Fixing (Obvious) | LOW EFFORT | - | Straightforward bug resolution |
|| Code Refactoring (Simple) | LOW EFFORT | - | Simple code cleanup and improvement |
|| Unit Test Writing | LOW EFFORT | - | Writing standard unit tests |
|| API Integration | ON | 2048-4096 | Integrating with external APIs and services |

## Integration with Nemotron 3 Super
When invoking Nemotron 3 Super for FULL-STACK ENGINEER-related tasks:
1. Use `enable_thinking: True` for complex feature development, debugging, and optimization
2. Set `reasoning_budget` to 4096 for complex tasks, reducing to 2048 for simpler API integrations
3. Use `low_effort: True` for routine coding tasks and simple bug fixes
4. Leverage the model's code generation capabilities to create boilerplate and standard implementations
5. Use the model to explain complex error messages and suggest fixes
6. Employ the model for reviewing code quality and suggesting improvements
7. Utilize the model's reasoning to trace through complex execution paths during debugging
8. Use the model to generate optimized implementations for performance-critical code sections
9. Leverage the model for creating comprehensive test cases for complex logic