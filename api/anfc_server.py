import logging

logging.basicConfig(
    filename="anfc_logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)
from fastapi import FastAPI
import torch
import pandas as pd
import numpy as np
import time
import sys
import os
import mlflow.pytorch
import mlflow
mlflow.set_tracking_uri("http://127.0.0.1:5000")

model = mlflow.pytorch.load_model("runs:/5b7d30f6d7ef46fbae4b674ff43dfa41/model")
model.eval()

# Allow import from parent folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from anfc_model import ANFC

app = FastAPI()

# Load trained model
model = ANFC()
model.load_state_dict(torch.load("models/anfc_model.pth"))
model.eval()

@app.post("/predict")
async def predict(metrics: dict):
    """
    Expected JSON:
    {
        "cpu": 75,
        "memory": 60,
        "disk": 50,
        "latency": 1.2
    }
    """

    # Convert to tensor
    data = [[
        metrics["cpu"],
        metrics["memory"],
        metrics["disk"],
        metrics["latency"]
    ]]

    X_tensor = torch.tensor(data, dtype=torch.float32).unsqueeze(0)
    

    with torch.no_grad():
        output = model(X_tensor)
        prob = torch.softmax(output, dim=1)[:, 1].item()

    # Policy Engine
    if prob > 0.85:
        action = "RESTART_POD"
    elif prob > 0.6:
        action = "SCALE_REPLICA"
    else:
        action = "MONITOR"
        logging.info(f"Score: {prob}, Action: {action}")

    return {
        "anomaly_score": round(prob, 4),
        "action": action,
        "timestamp": time.time()
    }
    app = FastAPI()

@app.get("/")
def home():
    return {"message": "ANFC AI Engine Running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict")
async def predict(metrics: dict):
    ...