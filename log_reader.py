import os

LOG_FILE = "system.log"

def read_recent_logs(lines=30):
    if not os.path.exists(LOG_FILE):
        return []

    with open(LOG_FILE, "r", encoding="utf-8", errors="ignore") as f:
        data = f.readlines()

    return [x.strip() for x in data[-lines:]]