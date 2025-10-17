import os
import json
import pandas as pd
from datetime import datetime
import paho.mqtt.client as mqtt

# ------------------------------
# 1️⃣ Setup data folder
# ------------------------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_FOLDER = os.path.join(PROJECT_ROOT, "data")

if not os.path.exists(DATA_FOLDER):
    os.makedirs(DATA_FOLDER)

print(f"CSV files will be saved in: {DATA_FOLDER}")

# ------------------------------
# 2️⃣ Function to save messages
# ------------------------------
def save_to_csv(messages):
    """Save list of messages to a timestamped CSV file"""
    if not messages:
        return

    df = pd.DataFrame(messages)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df.sort_values(by="timestamp", inplace=True)

    filename = f"water_usage_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    filepath = os.path.join(DATA_FOLDER, filename)
    df.to_csv(filepath, index=False)
    print(f"Saved {len(messages)} messages to {filepath}")

# ------------------------------
# 3️⃣ MQTT callbacks
# ------------------------------
messages = []

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT broker successfully.")
        client.subscribe("water/usage")
    else:
        print("Failed to connect, return code:", rc)

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
        messages.append(payload)
        print("Received message:", payload)

        # Save every message immediately
        if len(messages) >= 1:
            save_to_csv(messages)
            messages.clear()

    except Exception as e:
        print("Error processing message:", e)

# ------------------------------
# 4️⃣ Connect to local MQTT broker
# ------------------------------
broker = "localhost"
port = 1883

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(broker, port, 60)
print("Starting MQTT client loop... Press Ctrl+C to stop.")
client.loop_forever()
