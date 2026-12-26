import json
import random
import urllib.request
from datetime import datetime

url = "https://httpbin.org/post"

payload = {
    "device_id": "whz-lab-sensor-01",
    "location": "Zwickau Smart Lab",
    "temperature_c": round(random.uniform(19.0, 26.5), 2),
    "humidity_percent": round(random.uniform(40.0, 65.0), 1),
    "timestamp": datetime.now().isoformat(),
}

# Convert dictionary -> UTF-8 encoded JSON bytes for HTTP POST
body_bytes = json.dumps(payload).encode("utf-8")

request = urllib.request.Request(
    url=url,
    data=body_bytes,
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urllib.request.urlopen(request, timeout=10) as response:
    status_code = response.status
    echo_data = json.loads(response.read().decode("utf-8"))

print(f"HTTP Status: {status_code}")
print("Server received JSON:")
print(json.dumps(echo_data.get("json"), indent=2))
