import json
import urllib.request

# Open-Meteo public API (no API key required) — Zwickau / Chemnitz region coordinates
url = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=50.7189&longitude=12.4922&current=temperature_2m,relative_humidity_2m"
)

# 1. Send an HTTP GET request and read the response
with urllib.request.urlopen(url, timeout=10) as response:
    status_code = response.status
    raw_body = response.read().decode("utf-8")

# 2. Parse JSON string into a Python dictionary
data = json.loads(raw_body)
current = data.get("current", {})

print(f"HTTP Status: {status_code}")
print("Current weather reading:")
print(json.dumps(current, indent=2))
