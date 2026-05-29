# Observability Stack

## Overview
This directory contains the observability stack for monitoring and visualizing system metrics, logs, and traces. The stack includes:
- **Prometheus**: For metrics collection and storage
- **Grafana**: For visualization and dashboarding
- **Lange**: For LLM observability (including prompt management, tracing, and usage metrics)
- **PostgreSQL**: Primary database for Lange (user data, traces, prompts)
- **Redis**: Cache for Lange (session storage, temporary data)
- **ClickHouse**: Analytics backend for Lange (event storage, high-volume telemetry)

## How the Stack Works Together
The observability stack integrates multiple specialized systems to provide a full observability solution for LLM applications:

1. **Data Collection & Storage**
   - **Prometheus** scrapes metrics from configured targets (including application metrics, system metrics, and Lange internal metrics) and stores them in a time-series database.
   - **Lange** collects LLM-specific traces, prompts, completion tokens, and usage metrics directly from instrumented applications via its SDK or API.
   - Lange stores trace metadata and relational data in **PostgreSQL** (users, projects, prompts, etc.).
   - High-volume event data (spans, logs, telemetry) is written by Lange to **ClickHouse** for efficient analytical queries and long-term retention.
   - **Redis** is used by Lange for caching frequently accessed data (sessions, temporary buffers) to reduce latency and database load.

2. **Data Visualization & Exploration**
   - **Grafana** connects to Prometheus as a data source to create dashboards for system and application metrics (CPU, memory, request rates, error rates, custom Lange metrics exposed via Prometheus endpoint).
   - Lange provides its own web UI (accessible via port 3002) for exploring traces, viewing prompt performance, analyzing token usage, and managing prompt templates.
   - Grafana can also visualize data from ClickHouse via a plugin if desired, though Lange's UI is optimized for LLM observability.

3. **Alerting & Monitoring**
   - Prometheus alerting rules can fire based on collected metrics (e.g., high error rates, latency spikes) and send notifications via Alertmanager.
   - Lange’s UI allows setting alerts on trace attributes (e.g., latency thresholds, token usage spikes) and can integrate with external alerting systems via webhooks.

4. **Backups & Persistence**
   - Prometheus data is stored in the `prometheus-data` volume.
   - Grafana dashboard configurations, users, and preferences are stored in `grafana-data`.
   - Lange’s PostgreSQL data (users, prompts, metadata) persists in `lange-postgres-data`.
   - Lange’s Redis cache persists in `lange-redis-data` (though Redis can be ephemeral, persistence is enabled for durability).
   - ClickHouse data (events, traces) persists in `clickhouse-data`.

## Setup
Prerequisites:
- Docker and Docker Compose installed
- At least 2GB of RAM recommended
- Ports 9090 (Prometheus), 3004 (Grafana), and 3002 (Lange) must be available

## Installation
1. Navigate to this directory: `cd /home/stockwolfy/.hermes/infra/observability`
2. Review and adjust the `.env` file if needed (contains sensitive configuration)
3. Run: `docker compose up -d` to start all services

## Configuration
Each service has its own configuration directory:
- **Prometheus**: `prometheus/prometheus.yml`
- **Grafana**: `grafana/provisioning/` (datasources and dashboards)
- **Lange**: Configured via environment variables in docker-compose.yml (see below)
- **PostgreSQL**: Configured via environment variables (no additional config files needed)
- **Redis**: No additional configuration files; uses defaults
- **ClickHouse**: No additional configuration files; uses defaults

### Environment Variables
Key variables in `.env` or docker-compose.yml:
- `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` - for Lange PostgreSQL
- `RABBITMQ_USER`, `RABBITMQ_PASSWORD`, `RABBITMQ_VHOST` - for Lange RabbitMQ (if used)
- `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` - for Lange S3 compatibility
- `GF_SECURITY_ADMIN_PASSWORD` - Grafana admin password
- `NEXTAUTH_SECRET` - NextAuth secret for Lange
- `SALT` - Salt for Lange encryption
- `DATABASE_URL` - Full PostgreSQL connection string for Lange (constructed from above)
- `CLICKHOUSE_URL`, `CLICKHOUSE_MIGRATION_URL` - HTTP endpoints for ClickHouse
- `CLICKHOUSE_DB`, `CLICKHOUSE_USER`, `CLICKHOUSE_PASSWORD` - ClickHouse connection details
- `NEXTAUTH_URL`, `NEXT_PUBLIC_NEXTAUTH_URL`, `NEXT_PUBLIC_SERVER_URL` - NextAuth configuration for Lange

## Usage
### Access Points
- **Prometheus**: http://<host>:9090 (expression browser, alerting, targets)
- **Grafana**: http://<host>:3004 (default admin/admin - change on first login)
- **Lange**: http://<host>:3002 (LLM observability platform)

### Common Tasks
1. **Viewing Metrics**: Use Prometheus at :9090 or Grafana dashboards at :3004
2. **Creating Dashboards**: In Grafana, create new dashboards and add panels querying Prometheus (or ClickHouse if configured)
3. **LLM Monitoring**: Use Lange to trace LLM calls, track token usage, and manage prompts
4. **Setting Alerts**: Configure alerting rules in Prometheus or set up notifications in Grafana; Lange also supports alerting on trace attributes

## Maintenance
### Updating
```bash
# Pull latest images
docker compose pull
# Update specific service
docker compose pull <service_name>
# Restart services
docker compose up -d
```

### Backups
- **Prometheus**: Backup the `prometheus-data` volume
- **Grafana**: Backup the `grafana-data` volume
- **Lange**: Backup `lange-postgres-data` and `lange-redis-data` volumes
- **ClickHouse**: Backup the `clickhouse-data` volume

### Logs
```bash
# View logs for all services
docker compose logs -f
# View logs for specific service
docker compose logs -f <service_name>
```

### Troubleshooting
- **Port conflicts**: Check what's running on the expected ports and adjust docker-compose.yml if needed
- **Service not starting**: Check logs with `docker compose logs <service>`
- **Database connection issues**: Verify credentials in .env and ensure database services are healthy
- **Data not appearing in Grafana**: Verify Prometheus is scraped correctly and the datasource is configured
- **Lange errors**: Check Lange container logs for connection issues to PostgreSQL, Redis, or ClickHouse

## Service-Specific Documentation
Each service has its own README.md with detailed information:
- Prometheus: `prometheus/README.md`
- Grafana: `grafana/README.md`
- Lange: `lange/README.md`
- PostgreSQL: `../postgres/README.md` (if needed, otherwise refer to official PostgreSQL documentation)
- Redis: `redis/README.md`
- ClickHouse: `clickhouse/README.md`

---
*This README was generated as part of the Matrix requirement for all installations.*