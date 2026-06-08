import psutil
import time

def collect_metrics():
    return {
        "timestamp": time.time(),
        "cpu": psutil.cpu_percent(interval=0),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("C:\\").percent,
        "threads": psutil.cpu_count(),
        "load": psutil.getloadavg()[0] if hasattr(psutil, "getloadavg") else 0
    }