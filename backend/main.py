from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path
from datetime import datetime
import random

app = FastAPI(title="Smart Construction Safety Platform")

FRONTEND = Path(__file__).resolve().parent.parent / "frontend"

def generate_site_data():
    temperature = random.randint(25, 45)
    gas = random.randint(5, 95)
    worker_fall = random.random() < 0.08
    restricted = random.random() < 0.10
    helmet_missing = random.random() < 0.15
    machine_risk = random.random() < 0.12

    alerts = []

    if temperature >= 40:
        alerts.append({"level": "HIGH", "type": "Environment", "message": "High temperature detected"})
    if gas >= 75:
        alerts.append({"level": "HIGH", "type": "Environment", "message": "Unsafe gas level detected"})
    if worker_fall:
        alerts.append({"level": "CRITICAL", "type": "Wearable", "message": "Possible worker fall detected"})
    if restricted:
        alerts.append({"level": "HIGH", "type": "Camera", "message": "Worker entered restricted area"})
    if helmet_missing:
        alerts.append({"level": "MEDIUM", "type": "Camera", "message": "Safety helmet not detected"})
    if machine_risk:
        alerts.append({"level": "HIGH", "type": "Equipment", "message": "Unsafe equipment usage detected"})

    risk_score = min(
        100,
        temperature * 1.2 + gas * 0.45 +
        len(alerts) * 10 +
        (25 if worker_fall else 0)
    )

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "sensors": {
            "temperature_c": temperature,
            "gas_level": gas,
            "workers_online": random.randint(8, 25),
            "equipment_active": random.randint(2, 10)
        },
        "risk_score": round(risk_score, 1),
        "alerts": alerts
    }

@app.get("/")
def home():
    return FileResponse(FRONTEND / "index.html")

@app.get("/api/site-data")
def site_data():
    return generate_site_data()

@app.get("/health")
def health():
    return {"status": "healthy"}
