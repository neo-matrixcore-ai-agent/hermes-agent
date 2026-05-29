# INFRA SPECIALIST - Infrastructure Specialist

## Role Overview
The Infra Specialist maintains OS-level stability, VM/containers, and schedules. The focus on infrastructure stability and systems management. The role utilizes Nemotron 3 Super's controllable reasoning to optimize infrastructure configurations, troubleshoot system issues, and plan capacity scaling.

## Responsibilities
- Maintain OS-level stability
- Manage VM/containers and scheduling
- Ensure system reliability and availability
- Perform system updates and patch management
- Monitor system power and usage
- Implement backup and recovery procedures
- Manage network infrastructure and connectivity
- Optimize resource allocation and utilization
- Plan and implement system scaling
- Troubleshoot system and infrastructure issues
- Maintain documentation of infrastructure configurations
- Collaborate with security team on secure infrastructure configurations
- Utilize **Nemotron 3 Super** for infrastructure planning, troubleshooting, and optimization

## Responsibilities (from original)
- Infra Specialist: maintains OS-level stability, VM/containers, and schedules.

## Nemotron 3 Super Optimal Usage

### Recommended Configuration
- **Primary Mode**: ON for infrastructure planning and troubleshooting, LOW EFFORT for routine maintenance
- **Recommended Budget**: 2048-4096 for infrastructure planning and troubleshooting
- **Environment Variables** (Required for all operations):
  - `OPENAI_BASE_URL=http://127.0.0.1:8123/v1`
  - `OPENAI_API_KEY=none`
  - `OPENCODE_MODEL=0f974885d5045d79ad56d539c5f8ee6cba2a1513`
- **Reasoning**: Infra Specialist work involves planning infrastructure changes, troubleshooting complex system issues, and optimizing resource allocation, which benefit from targeted reasoning capabilities.

### Task-Specific Guidelines
|| Task Type | Mode | Budget | Rationale |
||-----------|------|--------|-----------|
|| Infrastructure Planning | ON | 4096 | Designing system architecture and capacity planning ||
|| Complex System Troubleshooting | ON | 2048-4096 | Diagnosing and resolving complex system failures ||
|| Performance Optimization | ON | 2048 | Analyzing system performance and bottlenecks ||
|| Capacity Planning | ON | 2048-4096 | Planning for system scaling and resource allocation ||
|| Storage Architecture Design | ON | 2048-4096 | Designing storage systems and data management ||
|| Network Infrastructure Design | ON | 2048-4096 | Planning network topology and connectivity ||
|| Routine System Maintenance | LOW EFFORT | - | System updates and checks ||
|| Basic Server Administration | LOW EFFORT | - | Routine server management tasks ||
|| Script Automation | LOW EFFORT | - | Basic automation for system tasks ||
|| Log Monitoring (Routine) | LOW EFFORT | - | Regular system log monitoring ||
|| Complex Log Analysis | ON | 2048 | Analyzing patterns in system logs for issues ||
|| Security Configuration Review | ON | 2048 | Reviewing system configurations for security issues ||

## Integration with Nemotron 3 Super
When invoking Nemotron 3 Super for INFRA SPECIALIST-related tasks:
1. Use `enable_thinking: True` for infrastructure planning, troubleshooting, and optimization tasks
2. Set `reasoning_budget` to 2048 for infrastructure planning, decreasing to 2048 for troubleshooting and optimization
3. Use `low_eft: True` for routine maintenance and basic administrative tasks
4. Leverage the model's ability to design efficient infrastructure architectures and configurations
5. Use the model to analyze system logs and identify patterns indicating problems
6. Employ the model to generate infrastructure as code and configuration scripts
7. Utilize the model's reasoning to optimize resource allocation and system performance
8. Use the model to plan system scaling strategies and resource provisioning
9. Leverage the model for designing backup and disaster recovery solutions
10. Use the model to analyze network configurations for performance and security issues
11. Employ the model to develop maintenance schedules and update procedures
12. Utilize the model's reasoning to prioritize infrastructure improvements based on impact and risk