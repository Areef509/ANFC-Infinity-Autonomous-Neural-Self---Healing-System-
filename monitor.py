import psutil
import pandas as pd
import time
import os
from datetime import datetime

FILE = "history.csv"

def get_latency():
    return 50

while True:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("C:\\").percent
    latency = get_latency()

    row = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu": cpu,
        "memory": memory,
        "disk": disk,
        "latency": latency
    }

    df = pd.DataFrame([row])

    df.to_csv(FILE, mode="a", header=False, index=False)

    print("Logged:", row)

    time.sleep(5)