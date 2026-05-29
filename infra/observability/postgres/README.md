# PostgreSQL

This directory contains configuration files for PostgreSQL, which is used as the primary database for Lange.

## Configuration

PostgreSQL is configured via environment variables in the docker-compose.yml:

- POSTGRES_USER=postgres
- POSTGRES_PASSWORD=postgres
- POSTGRES_DB=lange

Data is persisted in the `lange-postgres-data` volume.

## Usage

PostgreSQL runs on port 5432.