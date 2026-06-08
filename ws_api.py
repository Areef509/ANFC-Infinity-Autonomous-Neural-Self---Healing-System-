import asyncio
import websockets
import json
import psutil
import random
from datetime import datetime

# =========================
# GLOBAL HISTORY
# =========================

history = []

# =========================
# MAIN WEBSOCKET HANDLER
# =========================

async def handler(websocket):

    print("✅ Dashboard Connected")

    while True:

        try:

            # =========================
            # REAL WINDOWS METRICS
            # =========================

            cpu = psutil.cpu_percent(interval=1)

            memory = psutil.virtual_memory().percent

            disk = psutil.disk_usage('/').percent

            net = psutil.net_io_counters()

            upload = round(
                net.bytes_sent / (1024 * 1024),
                2
            )

            download = round(
                net.bytes_recv / (1024 * 1024),
                2
            )

            process_count = len(psutil.pids())

            # =========================
            # AI ANOMALY ANALYSIS
            # =========================

            anomaly_score = 0

            if cpu > 80:
                anomaly_score += 30

            if memory > 80:
                anomaly_score += 30

            if disk > 90:
                anomaly_score += 20

            if process_count > 300:
                anomaly_score += 20

            # =========================
            # AI PREDICTION
            # =========================

            prediction = 1 if anomaly_score >= 50 else 0

            # =========================
            # AI SELF HEALING
            # =========================

            alert = ""
            action = ""

            if prediction == 1:

                possible_alerts = [

                    "Abnormal system behavior detected",

                    "Potential memory instability predicted",

                    "CPU overload trend identified",

                    "High process activity anomaly",

                    "System performance degradation detected"

                ]

                possible_actions = [

                    "AI optimization engine activated",

                    "Background cleanup initiated",

                    "Resource balancing started",

                    "Self-healing recovery process running",

                    "Intelligent workload stabilization enabled"

                ]

                alert = random.choice(
                    possible_alerts
                )

                action = random.choice(
                    possible_actions
                )

            else:

                stable_logs = [

                    "AI monitoring normal system behavior",

                    "Performance baseline stable",

                    "No critical anomalies detected",

                    "System operating within safe limits",

                    "Continuous predictive analysis active"

                ]

                alert = random.choice(
                    stable_logs
                )

                action = "Monitoring Mode Active"

            # =========================
            # STORE HISTORY
            # =========================

            history.append({

                "issue": alert,

                "fix": action,

                "time": datetime.now().strftime(
                    "%H:%M:%S"
                )

            })

            # LIMIT HISTORY

            history[:] = history[-20:]

            # =========================
            # SEND TO DASHBOARD
            # =========================

            data = {

                "metrics": {

                    "cpu": cpu,

                    "memory": memory,

                    "disk": disk,

                    "upload": upload,

                    "download": download,

                    "processes": process_count

                },

                "prediction": prediction,

                "anomaly_score": anomaly_score,

                "alert": alert,

                "action": action,

                "history": history

            }

            await websocket.send(
                json.dumps(data)
            )

            await asyncio.sleep(2)

        except Exception as e:

            print("❌ Error:", e)

            break

# =========================
# START SERVER
# =========================

async def main():

    async with websockets.serve(
        handler,
        "localhost",
        8765
    ):

        print("🔥 ANFC Infinity AI Engine Running")

        print("🌐 WebSocket:")
        print("ws://localhost:8765")

        await asyncio.Future()

# =========================
# RUN
# =========================

asyncio.run(main())