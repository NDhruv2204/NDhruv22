import json
import random
from datetime import datetime

# 1. Simulate a sensor reading (dictionary in Python)
sensor_data = {
    "device_id": "whz-lab-sensor-01",
    "location": "Zwickau Smart Lab",
    "temperature_c": round(random.uniform(19.0, 26.5), 2),
    "humidity_percent": round(random.uniform(40.0, 65.0), 1),
    "timestamp": datetime.now().isoformat(),
}

# 2. Convert Python dictionary to JSON string (how APIs & MQTT send data)
json_payload = json.dumps(sensor_data, indent=2)

print("--- Simulated IoT Sensor Payload ---")
print(json_payload)
