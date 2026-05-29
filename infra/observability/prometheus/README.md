# Prometheus Monitoring

## Overview
Prometheus is an open-source monitoring and alerting toolkit originally built at SoundCloud. It collects and stores metrics as time series data, providing a powerful query language (PromQL) for analysis.

## Setup
Prerequisites:
- Docker and Docker Compose installed
- Approximately 512MB RAM minimum
- Port 9090 must be available

## Installation
This Prometheus instance is deployed as part of the observability stack using Docker Compose.

To install the entire observability stack (including Prometheus):
1. Navigate to the observability directory: `cd /home/stockwolfy/.hermes/infra/observability`
2. Ensure the `.env` file is configured (if needed)
3. Run: `docker compose up -d`

To install Prometheus standalone:
1. Create a directory for Prometheus configuration
2. Copy the prometheus.yml configuration file
3. Run: `docker run -d --name prometheus -p 9090:9090 -v $(pwd)/prometheus.yml:/etc/prometheus/prometheus.yml prom/prometheus`

## Configuration
The Prometheus configuration is located at `prometheus/prometheus.yml` relative to the observability directory.

Key configuration sections:
- `global`: Sets global scraping interval and evaluation interval
- `scrape_configs`: Defines what targets to scrape

Example prometheus.yml:
```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']
```

To modify:
1. Edit the file: `prometheus/prometheus.yml`
2. Restart the container: `docker compose restart prometheus`

## Usage
- Access the Prometheus expression browser at: `http://<host>:9090`
- Use PromQL to query metrics (e.g., `up`, `http_requests_total`)
- Set up alerting rules in the configuration file
- View all targets at: `http://<host>:9090/targets`

## Maintenance
- **Updating**: Pull the latest image and restart: `docker compose pull prometheus && docker compose up -d prometheus`
- **Backups**: The Prometheus data is stored in the `prometheus-data` volume. To back up, stop the container and copy the volume data.
- **Troubleshooting**:
  - **No targets showing**: Check that the scrape targets are reachable and the configuration is correct.
  - **High memory usage**: Consider increasing container memory limits or adjusting retention settings.
  - **Corrupted data**: Delete the `prometheus-data` volume and restart (will lose historical data).

## References
- Official Documentation: https://prometheus.io/docs/introduction/overview/
- Prometheus Querying (PromQL): https://prometheus.io/docs/prometheus/latest/querying/basics/