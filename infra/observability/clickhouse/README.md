# ClickHouse

This directory contains configuration files for ClickHouse, which is used as the analytics backend for Lange.

## Configuration

ClickHouse is configured via environment variables in the docker-compose.yml:

- `CLICKHOUSE_DB=lange`
- `CLICKHOUSE_USER=default`
- `CLICKHOUSE_PASSWORD=clickhouse`

Data is persisted in the `clickhouse_data` volume.

## Usage

ClickHouse runs on port 8123 (HTTP interface) and 9000/tcp, 9009/tcp for native interface.