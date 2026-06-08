# ml_model.py

import numpy as np
from sklearn.ensemble import IsolationForest
import joblib

# =========================
# GENERATE TRAINING DATA
# =========================
def generate_data(n=5000):
    cpu = np.random.normal(40, 15, n)
    memory = np.random.normal(50, 20, n)
    disk = np.random.normal(30, 10, n)
    latency = np.random.normal(50, 20, n)

    X = np.vstack([cpu, memory, disk, latency]).T
    return X

# =========================
# TRAIN MODEL
# =========================
def train():
    X = generate_data()

    model = IsolationForest(
        n_estimators=100,
        contamination=0.1,
        random_state=42
    )

    model.fit(X)

    joblib.dump(model, "anfc_model.pkl")
    print("✅ Model trained and saved")

if __name__ == "__main__":
    train()