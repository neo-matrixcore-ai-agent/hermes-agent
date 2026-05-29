# KILOS SKILLS FOR AGENT TASKS
# Proposed skills for Kilo that match common agent tasks in the Athena ecosystem

## Overview
Kilo's skill system allows for domain-specific workflows and specialized agent modes.
This document proposes skills that align with the roles and responsibilities of agents
in the Athena ecosystem, enabling agents to use Kilo more effectively for their specific tasks.

## Skill Format
Each skill should include:
- Skill name
- Description
- When to use
- Key capabilities
- Example usage
- Associated agent roles

## PROPOSED SKILLS

### 1. Security Policy Writing Skill
**Description**: A skill for writing, reviewing, and updating security policies and procedures.
**When to use**: Creating security policies, updating security documentation, writing security standards.
**Key Capabilities**:
- Security policy templates and frameworks
- Regulation and compliance guidance (ISO 27001, NIST, SOC 2, etc.)
- Security control catalogs and mappings
- Risk assessment integration
- Policy versioning and change management
**Example Usage**: 
```
/skill security-policy-write "Create a password policy for user authentication"
```
**Associated Roles**: 
- LOCK (Security & Infrastructure Lead)
- Security Specialist
- Security Automation Engineer

### 2. API Design Skill
**Description**: A skill for designing, documenting, and reviewing APIs.
**When to use**: Designing new APIs, updating existing APIs, creating API documentation.
**Key Capabilities**:
- OpenAPI/Swagger template generation
- API endpoint and method templates
- Request/response schema design
- API versioning strategies
- API documentation generation
- API testing considerations
**Example Usage**:
```
/skill api-design "Design a REST API for user management with CRUD operations"
```
**Associated Roles**: 
- API Engineer
- TRAINMAN (Connectivity & API Lead)
- Integration Engineer
- Full-Stack Engineer (backend aspects)

### 3. Reliability Engineering Skill
**Description**: A skill for designing and implementing reliable systems, SLOs/SLIs, and error budgets.
**When to use**: Setting up monitoring, defining service level objectives, creating error budget policies.
**Key Capabilities**:
- SLO/SLI template and definition
- Error budget calculation and policy templates
- Monitoring and observability setup templates
- Incident response and runbook templates
- Chaos engineering experiment templates
- Availability and latency optimization techniques
**Example Usage**:
```
/skill reliability-engineering "Define SLOs for a web API service with 99.9% availability and 200ms latency"
```
**Associated Roles**: 
- Reliability Engineer
- RAMA (Operations & Reliability Lead)
- SRE Specialist
- DevOps Engineer (deployment reliability aspects)

### 4. Data Pipeline Design Skill
**Description**: A skill for designing and implementing data pipelines, ETL/ELT processes, and data storage solutions.
**When to use**: Designing data ingestion, transformation, storage, and retrieval systems.
**Key Capabilities**:
- ETL/ELT pipeline templates
- Data transformation and mapping templates
- Data storage technology comparisons
- Data quality and validation frameworks
- Data warehouse and data lake design patterns
- Streaming and batch processing patterns
**Example Usage**:
```
/skill data-pipeline-design "Create a real-time data pipeline for stock market data ingestion"
```
**Associated Roles**: 
- Data Engineer
- AI Engineer (AI data aspects)
- Automation Engineer (data automation aspects)

### 5. Workflow Automation Skill
**Description**: A skill for designing and implementing automated workflows and integrations.
**When to use**: Creating automated processes, workflow automation, system integrations.
**Key Capabilities**:
- Workflow template and design patterns
- Integration pattern libraries
- Webhook and API integration templates
- Automation framework selections
- Error handling and retry patterns
- Workflow scheduling and triggering mechanisms
**Example Usage**:
```
/skill workflow-automation "Create an automated workflow for processing customer orders"
```
**Associated Roles**: 
- Automation Engineer
- DevOps Engineer (CI/CD workflow aspects)
- DevOps Engineer
- AI Engineer (AI workflow aspects)

### 6. Infrastructure as Code Skill
**Description**: A skill for designing and implementing infrastructure using code-based approaches.
**When to use**: Defining infrastructure, deploying resources, managing configuration.
**Key Capabilities**:
- Infrastructure as code templates (Terraform, CloudFormation, CDK)
- Resource provisioning templates
- Configuration management patterns
- Environment promotion strategies
- Drift detection and correction patterns
- Security scanning and compliance templates
**Example Usage**:
```
/skill infrastructure-as-code "Create Terraform configuration for a Kubernetes cluster"
```
**Associated Roles**: 
- Infra Specialist
- DevOps Engineer
- LOCK (infrastructure security aspects)
- LOCK (infrastructure stability aspects)

### 7. User Experience Design Skill
**Description**: A skill for designing and evaluating user interfaces and user experiences.
**When to use**: Designing user interfaces, improving user experiences, conducting usability tests.
**Key Capabilities**:
- UI/UX design principles and guidelines
- Wireframing and prototyping templates
- Usability testing frameworks
- Accessibility guidelines (WCAG)
- User journey mapping
- Interaction design patterns
**Example Usage**:
```
/skill ux-design "Design a user dashboard for monitoring system metrics"
```
**Associated Roles**: 
- UX Researcher
- HAMANN (Support & UX Lead)
- Technical Writer (documentation UX aspects)
- UX Researcher (usability testing aspects)

### 8. Documentation Writing Skill
**Description**: A skill for creating clear, accurate, and user-friendly technical documentation.
**When to use**: Writing API docs, user guides, technical documentation, tutorials.
**Key Capabilities**:
- Documentation templates and frameworks
- API documentation standards (OpenAPI, Swagger, etc.)
- Technical writing best practices
- Tutorial and guide creation templates
- Diagram and illustration generation
- Version control and change management for documentation
**Example Usage**:
```
/skill documentation-write "Create user guide for a new authentication system"
```
**Associated Roles**: 
- Technical Writer
- HAMANn (Support & Ux Lead)
- UX Researcher (documentation research aspects)
- All agents (for documenting their work)

### 9. Performance Optimization Skill
**Description**: A skill for optimizing system performance, latency, and resource utilization.
**When to use**: Optimizing application performance, database queries, system throughput.
**Key Capabilities**:
- Performance profiling techniques
- Bottleneck identification and resolution
- Caching strategy templates
- Database optimization patterns
- Load balancing and scaling patterns
- Resource utilization analysis
**Example Usage**:
```
/skill performance-optimization "Optimize database query performance for reporting module"
```
**Associated Roles**: 
- Reliability Engineer (performance aspects)
- DevOps Engineer (deployment performance aspects)
- Full-Stack Engineer (application performance aspects)
- Infra Specialist (infrastructure performance aspects)
- Automation Engineer (workflow performance aspects)

### 10. Incident Response Skill
**Description**: A skill for responding to, investigating, and learning from incidents.
**When to use**: Responding to incidents, conducting post-mortem analysis, improving incident response.
**Key Capabilities**:
- Incident response playbook templates
- Post-mortem analysis frameworks
- Communication and notification templates
- Blameless culture guidelines
- Incident classification and severity templates
- Remediation and prevention tracking
**Example Usage**:
```
/skill incident-response "Respond to a database outage incident"
```
**Associated Roles**: 
- RAMA (Operations & Reliability Lead)
- Reliability Engineer
- SRE Specialist
- LOCK (security incident aspects)
- HAMANN (support incident aspects)
- All agents (for incident reporting)

## SKILL IMPLEMENTATION GUIDELINES
For each skill, Kilo should provide:
1. A dedicated agent mode accessible via `/agent skill-name`
2. Relevant templates and examples accessible via templates and examples commands
3. Integration with the skill system for sharing and reusability
4. Documentation and examples for effective usage

## AGENT-SPECIFIC SKILL RECOMMENDATIONS
Each agent should have a "Recommended Skills" section in their documentation that lists:
1. Skills most relevant to their role
2. How they would use those skills in their work
3. Examples of skill usage for common tasks

Example for LOCK:
"Recommended Skills
This agent frequently uses the Security Policy Writing, Infrastructure as Code, and Incident Response skills:
- Security Policy Writing: For creating and updating security policies
- Infrastructure as Code: For defining and managing security infrastructure
- Incident Response: For responding to security incidents
See the Kilo Skills documentation for detailed usage instructions."