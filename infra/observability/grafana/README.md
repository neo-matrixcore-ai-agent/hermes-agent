# Grafana Visualization

## Overview
Grafana is an open-source platform for monitoring and observability. It allows you to query, visualize, alert on, and understand your metrics no matter where they are stored. It provides tools to turn your time-series database (TSDB) data into beautiful graphs and visualizations.

## Setup
Prerequisites:
- Docker and Docker Compose installed
- Approximately 512MB RAM minimum
- Port 3004 must be available (mapped from internal 3000)
- A data source (such as Prometheus) configured and accessible

## Installation
This Grafana instance is deployed as part of the observability stack using Docker Compose.

To install the entire observability stack (including Grafana):
1. Navigate to the observability directory: `cd /home/stockwolfy/.hermes/infra/observability`
2. Ensure the `.env` file is configured (if needed)
3. Run: `docker compose up -d`

To install Grafana standalone:
1. Run: `docker run -d --name grafana -p 3000:3000 grafana/grafana`
2. Access via `http://localhost:3000` (default admin/admin)

## Configuration
Grafana configuration is managed through provisioning files located in `grafana/provisioning/` relative to the observatory directory.

### Provisioning
- **Data Sources**: Defined in `grafana/provisioning/datasources/datasource.yaml`
- **Dashboards**: Defined in `grafana/provisioning/dashboards/dashboard.yaml` and the actual dashboard JSON files (to be placed in the directory specified)

Example datasources.yaml:
```yaml
apiVersion: 1
datasources:
  - name: Prometheus
    type: prometheus
    access: proxy
    url: http://prometheus:9090
    isDefault: true
```

Example dashboard.yaml (defines where to look for dashboards):
```yaml
apiVersion: 1
providers:
  - name: 'default'
    orgId: 1
    folder: ''
    type: file
    options:
      path: /var/lib/grafana/dashboards
```

To modify:
1. Edit the respective YAML files in `grafana/provisioning/`
2. Restart the container: `docker compose restart grafana`

## Usage
- Access the Grafana web interface at: `http://<host>:3004`
- Default login: `admin` / `admin` (change password on first login)
- Add data sources (Prometheus is pre-configured via provisioning)
- Create dashboards by clicking "+" -> "Dashboard"
- Add panels and select Prometheus as the data source
- Use PromQL in the panel query field (e.g., `rate(http_requests_total[5m])`)
- Set up alerts by clicking the bell icon in a panel

## Maintenance
- **Updating**: Pull the latest image and restart: `docker compose pull grafana && docker compose up -d grafana`
- **Backups**: Grafana stores its data (dashboards, users, etc.) in the `grafana-data` volume. To back up, stop the container and copy the volume data.
- **Reset Admin Password**: If you forget the admin password, you can reset it by:
  1. Stopping the container: `docker compose stop grafana`
  2. Running: `docker run --rm -v grafana-data:/var/lib/grafana grafana/grafana grafana-cli admin reset-admin-password`
  3. Starting the container again: `docker compose start grafana`
- **Provisioning Issues**: If dashboards or data sources don't appear, check the logs: `docker compose logs grafana`

## Troubleshooting
- **Cannot connect to data source**: Verify the data source URL and that the target service is running (e.g., Prometheus on port 9090).
- **Dashboard not showing data**: Check the panel query and ensure the time range is appropriate.
- **Slow performance**: Consider simplifying queries or reducing the data range.
- **Authentication issues**: Ensure you're using the correct credentials (default admin/admin unless changed).

## References
- Official Documentation: https://grafana.com/docs/
- Getting Started Guide: https://grafana.com/tutorials/getting-started
- Prometheus Data Source: https://grafana.com/docs/grafana/latest/datasources/prometheus/