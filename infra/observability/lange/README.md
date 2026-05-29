# Lange

This directory contains configuration files for Lange, the LLM observability platform.

## Configuration

Lange is configured via environment variables in the docker-compose.yml:

- Database (PostgreSQL):
  - `DATABASE_URL=postgresql://postgres:postgres@lange-postgres:5432/lange`

- ClickHouse:
  - `CLICKHOUSE_URL=http://clickhouse:8123`
  - `CLICKHOUSE_MIGRATION_URL=http://clickhouse:8123`
  - `CLICKHOUSE_DATABASE=lange`
  - `CLICKHOUSE_USER=default`
  - `CLICKHOUSE_PASSWORD=clickhouse`

- NextAuth:
  - `NEXTAUTH_URL=http://localhost:3002`
  - `NEXTAUTH_SECRET=secret`

- Other:
  - `SALT=salt`salt`
  - `NEXTAUTH_SECRET=secret`

Data is persisted in the `lange-postgres-data` and `lange-redis-data` volumes.

## Usage

Lange provides a web interface on port 3002 for tracing LLM calls, managing prompts, and viewing usage metrics.