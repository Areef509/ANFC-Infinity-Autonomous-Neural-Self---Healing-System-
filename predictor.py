import pandas as pd

def predict_risk():
    try:
        df = pd.read_csv("history.csv")

        # Required columns
        needed = ["cpu", "memory", "disk", "latency"]

        # Auto-create missing columns
        for col in needed:
            if col not in df.columns:
                df[col] = 0

        # Convert to numeric safely
        for col in needed:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        # Drop invalid rows
        df = df.dropna()

        if len(df) < 5:
            return {
                "risk": "LOW",
                "reason": "insufficient_history"
            }

        last = df.tail(5)

        cpu_avg = last["cpu"].mean()
        mem_avg = last["memory"].mean()
        disk_avg = last["disk"].mean()
        lat_avg = last["latency"].mean()

        mem_trend = last["memory"].iloc[-1] - last["memory"].iloc[0]
        cpu_trend = last["cpu"].iloc[-1] - last["cpu"].iloc[0]

        if disk_avg > 92:
            return {"risk": "HIGH", "reason": "disk_filling"}

        if mem_avg > 85 and mem_trend > 2:
            return {"risk": "HIGH", "reason": "memory_leak_forming"}

        if cpu_avg > 85 and cpu_trend > 5:
            return {"risk": "HIGH", "reason": "cpu_overload_forming"}

        if lat_avg > 200:
            return {"risk": "HIGH", "reason": "latency_degrading"}

        return {"risk": "LOW", "reason": "stable"}

    except Exception as e:
        return {
            "risk": "LOW",
            "reason": str(e)
        }

if __name__ == "__main__":
    print(predict_risk())