# Plane.so Installation README

## Overview
Plane.so is an open-source project management tool, designed as an open-source alternative to tools like Jira, Linear, and Asana. This deployment provides a self-hosted instance using Docker Compose.

## Setup
Prerequisites:
- Docker and Docker Compose installed on the host.
- At least 2GB of RAM recommended.
- Ports 3001 (HTTP) and 3003 (HTTPS) must be available.

## Installation
1. Clone or copy the Plane.so source code (if building from source) or ensure the Docker Compose file is present.
2. Copy the provided `.env` file (or create one) with the required environment variables.
3. Run `docker compose up -d` to start all services.

## Configuration
Edit the `.env` file in the same directory as `docker-compose.yml` to adjust:
- **Database**: `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`
- **RabbitMQ**: `RABBITMQ_USER`, `RABBITMQ_PASSWORD`, `RABBITMQ_VHOST`
- **MinIO/S3**: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_S3_BUCKET_NAME`, `AWS_S3_ENDPOINT_URL`
- **Ports**: `LISTEN_HTTP_PORT` (default 3001) and `LISTEN_HTTPS_PORT` (default 3003)
- **Security**: Change `SECRET_KEY` and `LIVE_SERVER_SECRET_KEY` to strong random values.
- **File size**: `FILE_SIZE_LIMIT` (in bytes, default 5242880 = 5MB)

## Usage
- Access the web interface at `http://<host>:3001` (or HTTPS on port 3003).
- First-time setup will prompt to create an admin account.
- Use the API at `http://<host>:8000` for programmatic access.
- Monitor services with `docker compose ps`.
- View logs with `docker compose logs -f <service>`.

## Troubleshooting
- **Service not starting**: Check logs with `docker compose logs <service>`.
- **Port already in use**: Change the port in `.env` and update the `ports` section in `docker-compose.yml` if needed.
- **Database connection errors**: Ensure the `db` service is healthy and the `DATABASE_URL` is correct.

## Maintenance
- **Updating**: Pull the latest code (if applicable) and run `docker compose pull && docker compose up -d`.
- **Backups**: Backup the PostgreSQL data volume (`pgdata`) and MinIO data (`minio_data`).
- **Cleanup**: Run `docker compose down -v` to remove containers and volumes.

---
*This README was generated as part of the Matrix requirement for all installations.*