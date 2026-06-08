# predictive_model.py

import joblib
import numpy as np

# Load trained model
model = joblib.load("anfc_model.pkl")

def predict_risk_live(cpu, memory, disk, latency):

    X = np.array([[cpu, memory, disk, latency]])

    pred = model.predict(X)[0]           # -1 anomaly
    score = model.decision_function(X)[0]

    anomaly_score = round(abs(score), 3)

    # Risk decision
    if pred == -1:
        if anomaly_score > 0.2:
            risk = "HIGH"
            risk_reason = "critical_anomaly"
        else:
            risk = "MEDIUM"
            risk_reason = "weak_anomaly"
    else:
        risk = "LOW"
        risk_reason = "stable"

    # Root cause logic
    if cpu > 85:
        root = "cpu_spike"
    elif memory > 90:
        root = "memory_pressure"
    elif disk > 95:
        root = "disk_full"
    elif latency > 200:
        root = "high_latency"
    else:
        root = "normal"

    return {
        "risk": risk,
        "risk_reason": risk_reason,
        "anomaly_score": anomaly_score,
        "confidence": round(0.85 + anomaly_score, 2),
        "root_cause": root
    }


def self_heal(root):

    actions = {
        "cpu_spike": "scale_down_process",
        "memory_pressure": "clear_memory_cache",
        "disk_full": "cleanup_disk_space",
        "high_latency": "restart_network_service",
        "normal": "monitoring"
    }

    return actions.get(root, "monitoring")