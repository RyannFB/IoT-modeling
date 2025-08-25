import requests
import time
import random
import sys

CONTROLLER_URL = "http://localhost:5000/ingest"
DEVICE_ID = sys.argv[1] if len(sys.argv) > 1 else "device_X"

while True:
    payload = {
        "device_id": DEVICE_ID,
        "temperature": round(random.uniform(20.0, 30.0), 2),
        "humidity": round(random.uniform(40.0, 70.0), 2)
    }
    try:
        r = requests.post(CONTROLLER_URL, json=payload)
        print(f"[{DEVICE_ID}] Enviado: {payload} | Resposta: {r.json()}")
    except Exception as e:
        print(f"Erro: {e}")
    time.sleep(5)
