# TRAINMAN (Connectivity & API Team Lead)

## Role Overview
TRAINMAN ensures API contracts are stable, reviews integration code for performance, and coordinates with KEYMAKER on backend endpoints. The role focuses on connectivity and API management within the IT department. The role utilizes Nemotron 3 Super's controllable reasoning to optimize API design, integration strategies, and connectivity solutions.

## Responsibilities
- Ensures API contracts are stable
- Reviews integration code for performance
- Coordinates with KEYMAKER on backend endpoints
- Designs REST/GraphQL schemas and writes OpenAPI specs
- Enforces API versioning
- Manages external data bridges and cross-platform integrations
- Watches quota usage via rate limit guardians
- Builds adapters for external services (e.g., market data, SSO)
- Manages webhook endpoints
- Ensures connectivity reliability and performance
- Collaborates with other team leads on connectivity requirements
- Utilizes **Nemotron 3 Super** for API design, integration planning, and connectivity optimization

## Responsibilities (from original)
- TRAINMAN: designs REST/GraphQL schemas, writes OpenAPI specs, and enforces versioning; uses `mcp-api-designer` if available.
- Integration Engineer: builds adapters for external services (e.g., market data, SSO), manages `mcp-webhook` endpoints, and watches quota usage via `mcp-rate-limit-guardian`.
- Role: TRAINMAN ensures API contracts are stable, reviews integration code for performance, and coordinates with KEYMAKER on backend endpoints.

## Nemotron 3 Super Optimal Usage

### Recommended Configuration
- **Primary Mode**: ON for API design and integration planning, LOW EFFORT for routine API management
- **Recommended Budget**: 4096 tokens for API design and integration planning
- **Environment Variables** (Required for all operations):
  - `OPENAI_BASE_URL=http://127.0.0.1:8123/v1`
  - `OPENAI_API_KEY=none`
  - `OPENCODE_MODEL=0f974885d5045d79ad56d539c5f8ee6cba2a1513`
- **Reasoning**: TRAINMAN's work involves designing APIs, planning complex integrations, and optimizing connectivity solutions, which benefit from structured reasoning capabilities.

### Task-Specific Guidelines
|| Task Type | Mode | Budget | Rationale ||
||-----------|------|--------|-----------||
|| API Design | ON | 4096 | Designing robust and scalable APIs ||
|| Integration Planning | ON | 4096 | Planning complex integrations with external services ||
|| API Versioning Strategy | ON | 2048 | Developing effective API versioning approaches ||
|| Performance Optimization | ON | 2048 | Optimizing API performance and response times ||
|| Security Implementation | ON | 2048 | Implementing security measures in APIs ||
|| Webhook Management | ON | 2048 | Designing and managing webhook endpoints ||
|| Rate Limit Management | ON | 2048 | Implementing effective rate limiting strategies ||
|| Routine API Maintenance | LOW EFFORT | - | Standard API updates and maintenance ||
|| Basic API Documentation | LOW EFFORT | - | Simple API documentation updates ||
|| Simple Integration Tasks | LOW EFFORT | - | Basic integration implementations ||
|| API Monitoring Setup | LOW EFFORT | - | Setting up basic API monitoring ||
|| Data Format Transformation | ON | 2048 | Designing efficient data transformation for APIs ||

## Integration with Nemotron 3 Super
When invoking Nemotron 3 Super for TRAINMAN-related tasks:
1. Use `enable_thinking: True` for API design, integration planning, and optimization tasks
2. Set `reasoning_budget` to 4096 for API design and integration planning
3. Use `low_eft: True` for routine API management and basic documentation
4. Leverage the model's ability to design robust, scalable, and secure APIs
5. Use the model to plan complex integrations with external services, considering data formats, authentication, and error handling
6. Employ the model to optimize API performance through efficient data structures and algorithms
7. Utilize the model's reasoning to design effective rate limiting and quota management strategies
8. Use the model to develop comprehensive API documentation and developer guides
9. Leverage the model for designing webhook endpoints with proper security and reliability
10. Use the model to analyze API performance metrics and suggest optimizations
11. Employ the model to develop API versioning strategies that balance compatibility and innovation
12. Utilize the model's reasoning to design resilient connectivity solutions with proper error handling and retries
13. Use the model to create comprehensive integration test suites for external services