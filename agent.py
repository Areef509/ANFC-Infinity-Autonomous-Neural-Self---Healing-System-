import asyncio
import websockets
import json
import psutil
import time

async def send_metrics():
    uri = "ws://localhost:8765"

    while True:
        try:
            async with websockets.connect(uri) as ws:
                while True:
                    data = {
                        "cpu": psutil.cpu_percent(),
                        "memory": psutil.virtual_memory().percent,
                        "disk": psutil.disk_usage('/').percent
                    }

                    await ws.send(json.dumps(data))
                    await asyncio.sleep(2)

        except:
            print("Reconnecting...")
            await asyncio.sleep(3)

asyncio.run(send_metrics())