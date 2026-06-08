import time
import requests

while True:
    try:
        res = requests.get("http://127.0.0.1:5000/predict")
        print(res.json())
    except:
        print("Server not running")

    time.sleep(3)  # every 2 seconds