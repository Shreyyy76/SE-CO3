# Architecture

```text
Wearable Devices ─┐
Surveillance Cameras ─┤
IoT Sensors ──────────┤
                      ▼
              FastAPI Backend
                      │
              Risk Detection
                      │
              Safety Alerts
                      ▼
             Web Dashboard
                      │
                      ▼
                Site Supervisor

Docker packages the application so it can run consistently on different machines.
```

## Main components

- Wearables: simulated fall/safety events.
- Cameras: simulated restricted-area and helmet detection events.
- IoT sensors: simulated temperature and gas measurements.
- FastAPI backend: receives/generates data and calculates a simple risk score.
- Dashboard: displays current site status and alerts.
- Docker: packages the application for repeatable deployment.
