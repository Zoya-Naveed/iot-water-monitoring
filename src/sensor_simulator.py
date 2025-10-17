import random
import time
import json
from datetime import datetime

def generate_water_data():
    """
    Generate simulated water sensor data.
    Returns a dictionary with timestamp, flow rate, pressure, total usage, and leak detection.
    """
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "flow_rate": round(random.uniform(0.1, 10.0), 2),  # litres per second
        "pressure": round(random.uniform(1.0, 3.5), 2),    # bar
        "total_usage": round(random.uniform(100, 500), 2), # litres
        "leak_detected": random.choice([True, False])
    }

if __name__ == "__main__":
    while True:
        data = generate_water_data()
        print(json.dumps(data))  # Print as JSON for easy consumption
        time.sleep(2)  # Wait 2 seconds before generating next reading
