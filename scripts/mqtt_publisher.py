import paho.mqtt.client as mqtt
import time
import random
import json

BROKER = "test.mosquitto.org"
TOPIC = "smartcity/devices"

client = mqtt.Client("iot-simulator")

client.connect(BROKER, 1883, 60)
client.loop_start()

try:
    while True:
        payload = {
            "device_id": "devA",
            "temperature": round(random.uniform(20, 30), 2),
            "humidity": round(random.uniform(40, 60), 2)
        }
        client.publish(TOPIC, json.dumps(payload))
        print(f"[MQTT] Publicado: {payload}")
        time.sleep(5)
except KeyboardInterrupt:
    print("Encerrando publisher...")
    client.loop_stop()
    client.disconnect()
