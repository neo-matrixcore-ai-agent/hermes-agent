# INTEGRATION ENGINEER - Network Specialist

## Role Overview
The Integration Engineer builds adapters for external services (e.g., market data, SSO), manages `mcp-webhook` endpoints, and watches quota usage via `mcp-rate-limit-guardian`. The role focuses on integrating external systems and services with the platform. The role utilizes Nemotron 3 Super's controllable reasoning to design robust integrations, handle complex data transformations, and optimize connection reliability.

## Responsibilities
- Build adapters for external services (e.g., market data, SSO)
- Manage `mcp-webhook` endpoints
- Monitor quota usage via `mcp-rate-limit-guardian`
- Develop and maintain integration adapters
- Handle data transformation and mapping between systems
- Implement error handling and retry mechanisms in integrations
- Monitor integration performance and reliability
- Ensure data consistency across integrated systems
- Troubleshoot integration failures and data inconsistencies
- Maintain documentation of integration interfaces
- Stay current with third-party APIs and integration technologies
- Collaborate with API engineers on interface design
- Collaborate with security team on secure integration practices
- Utilize **Nemotron 3 Super** for integration design, data transformation planning, and troubleshooting

## Responsibilities (from original)
- Integration Engineer: builds adapters for external services (e.g., market data, SSO), manages `mcp-webhook` endpoints, and watches quota usage via `mcp-rate-limit-guardian`.

## Nemotron 3 Super Optimal Usage

### Recommended Configuration
- **Primary Mode**: ON for integration design and complex troubleshooting, LOW EFFORT for routine integrations
- **Recommended Budget**: 2048-4096 for integration design and troubleshooting
- **Environment Variables** (Required for all operations):
  - `OPENAI_BASE_URL=http://127.0.0.1:8123/v1`
  - `OPENAI_API_KEY=none`
  - `OPENCODE_MODEL=0f974885d5045d79ad56d539c5f8ee6cba2a1513`
- **Reasoning**: Integration Engineer work involves designing complex integrations, handling intricate data transformations, and troubleshooting integration failures, which benefit from targeted reasoning capabilities.

### Task-Specific Guidelines
|| Task Type | Mode | Budget | Rationale |
||-----------|------|--------|-----------|
|| Integration Architecture Design | ON | 4096 | Designing complex integration architectures ||
|| Data Transformation Design | ON | 2048-4096 | Designing complex data mapping and transformation logic ||
|| API Adapter Development | ON | 2048 | Building adapters for complex third-party APIs ||
|| Error Handling Design | ON | 2048 | Designing robust error handling and retry mechanisms ||
|| Performance Optimization | ON | 2048 | Optimizing integration performance and throughput ||
|| Troubleshooting Complex Integrations | ON | 2048-4096 | Diagnosing and resolving complex integration failures ||
|| Routine Integration Maintenance | LOW EFFORT | - | Standard integration updates and maintenance ||
|| Simple Adapter Creation | LOW EFFORT | - | Building basic adapters for simple APIs ||
|| Basic Data Mapping | LOW EFFORT | - | Simple data transformation tasks ||
|| Integration Testing Setup | LOW EFFORT | - | Setting up basic integration tests ||
|| Configuration Management | LOW EFFORT | - | Managing integration configurations ||
|| Webhook Endpoint Maintenance | LOW EFFORT | - | Maintaining wwebhook endpoints ||
|| Rate Limit Monitoring | LOW EFFORT | - | Monitoring API quota usage ||
|| Third-Party API Analysis = ON = 2048 = Analyzing third-party API documentation and limits =
||

## Integration with Nemotron 3 Super
When invoking Nemotron 3 Super for INTEGRATION ENGINEER-related tasks:
1. Use `enable_thinking: True` for integration design, data transformation planning, and troubleshooting
2. Set `reasoning_budget` to 2048-4096 for integration design and troubleshooting, lower for simpler tasks
3. Use `low_effort: True` for routine integration maintenance and basic adapter creation
4. Leverage the model's ability to design robust integration architectures with proper error handling
5. Use the model to design complex data transformation logic between different data formats
6. Employ the model to build adapters for third-party APIs with appropriate authentication and error handling
7. Utilize the model's reasoning to design effective retry mechanisms and error handling strategies
8. Use the model to optimize integration performance through efficient data processing and caching
9. Leverage the model for troubleshooting integration failures by analyzing logs and error patterns
10. Use the model to design monitoring and alerting systems for integration health
11. Employ the model to develop comprehensive integration documentation and runbooks
12. Use the model to analyze third-party API documentation for rate limits, authentication requirements, and data formats
13. Utilize the model's reasoning to design resilient integrations that handle network failures and service downtime
14. Use the model to create comprehensive test suites for integrations under various failure conditions
15. Leverage the model to stay current with integration best practices by analyzing APIs and architectural patterns
16. Use the model to design secure integrates with proper authentication, authorization, and data protection