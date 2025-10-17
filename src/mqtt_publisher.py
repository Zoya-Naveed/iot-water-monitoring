import json
import time
import paho.mqtt.client as mqtt
from sensor_simulator import generate_water_data

broker = "localhost"
port = 1883
topic = "water/usage"

client = mqtt.Client()
client.connect(broker, port, 60)

while True:
    payload = generate_water_data()
    client.publish(topic, json.dumps(payload))
    print("Published:", payload)
    time.sleep(2)
