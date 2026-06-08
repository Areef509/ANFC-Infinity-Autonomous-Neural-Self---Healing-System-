import pandas as pd
import numpy as np
import os

np.random.seed(42)

rows = 10000
timestamps = pd.date_range(start="2025-01-01", periods=rows, freq="min")

cpu = np.random.normal(50, 5, rows)
memory = np.random.normal(55, 5, rows)
disk = np.random.normal(40, 4, rows)
latency = np.random.normal(100, 10, rows)

label = np.zeros(rows)

# Create realistic failure events
for _ in range(15):
    crash_point = np.random.randint(200, rows - 200)

    # Gradual degradation 30 mins before crash
    for i in range(30):
        idx = crash_point - i
        cpu[idx] += i * 1.2
        memory[idx] += i * 0.8
        latency[idx] += i * 5

    # Crash spike
    cpu[crash_point] = 99
    memory[crash_point] = 98
    latency[crash_point] = 400

    # Label PRE-failure region
    label[crash_point-30:crash_point] = 1

cpu = np.clip(cpu, 0, 100)
memory = np.clip(memory, 0, 100)
disk = np.clip(disk, 0, 100)

df = pd.DataFrame({
    "timestamp": timestamps,
    "cpu": cpu,
    "memory": memory,
    "disk": disk,
    "latency": latency,
    "label": label
})

os.makedirs("logs", exist_ok=True)
df.to_csv("logs/server_logs.csv", index=False)

print("✅ Predictive logs generated!")
print(df["label"].value_counts())