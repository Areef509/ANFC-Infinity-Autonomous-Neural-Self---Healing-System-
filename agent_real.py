import requests
import psutil
import time
import socket

SERVER_URL = "http://127.0.0.1:5000/agent-data"

HOSTNAME = socket.gethostname()   # REAL system name

print(f"Running REAL SYSTEM: {HOSTNAME}")

while True:
    try:
        data = {
            "host": HOSTNAME,
            "cpu": psutil.cpu_percent(interval=1),
            "memory": psutil.virtual_memory().percent,
            "disk": psutil.disk_usage('/').percent,
            "latency": 50
        }

        requests.post(SERVER_URL, json=data)

    except Exception as e:
        print("Error:", e)

    time.sleep(3)