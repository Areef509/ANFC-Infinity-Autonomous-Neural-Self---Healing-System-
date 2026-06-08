import re

def infer_root_cause(metrics_window, logs):

    latest = metrics_window[-1]

    scores = {}

    # Trend analysis
    mem_rise = metrics_window[-1]["memory"] - metrics_window[0]["memory"]
    cpu_rise = metrics_window[-1]["cpu"] - metrics_window[0]["cpu"]

    if mem_rise > 8:
        scores["memory_leak"] = scores.get("memory_leak", 0) + 3

    if latest["cpu"] > 85 or cpu_rise > 20:
        scores["cpu_saturation"] = scores.get("cpu_saturation", 0) + 3

    if latest["disk"] > 90:
        scores["disk_pressure"] = scores.get("disk_pressure", 0) + 3

    # Log semantics
    for line in logs:
        l = line.lower()

        if "outofmemory" in l or "memoryerror" in l:
            scores["memory_leak"] = scores.get("memory_leak", 0) + 5

        if "timeout" in l or "latency" in l:
            scores["network_timeout"] = scores.get("network_timeout", 0) + 4

        if "deadlock" in l or "hung thread" in l:
            scores["thread_deadlock"] = scores.get("thread_deadlock", 0) + 5

        if "disk full" in l or "no space left" in l:
            scores["disk_pressure"] = scores.get("disk_pressure", 0) + 5

        if "crash" in l or "segmentation fault" in l:
            scores["service_crash"] = scores.get("service_crash", 0) + 5

    if not scores:
        return ("normal", 0.90)

    cause = max(scores, key=scores.get)
    confidence = min(scores[cause] / 10, 0.99)

    return (cause, confidence)