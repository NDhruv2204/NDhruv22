import json
import random
import urllib.request
from datetime import datetime, timezone

WEATHER_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=50.7189&longitude=12.4922&current=temperature_2m,relative_humidity_2m"
)
POST_URL = "https://httpbin.org/post"


def fetch_outdoor_weather() -> dict:
    with urllib.request.urlopen(WEATHER_URL, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))
    current = data.get("current", {})
    return {
        "outdoor_temp_c": current.get("temperature_2m"),
        "outdoor_humidity_percent": current.get("relative_humidity_2m"),
        "weather_observed_at": current.get("time"),
    }


def build_telemetry_payload(weather: dict) -> dict:
    return {
        "device_id": "whz-lab-sensor-01",
        "location": "Zwickau Smart Lab",
        "indoor_temp_c": round(random.uniform(19.0, 26.5), 2),
        "indoor_humidity_percent": round(random.uniform(40.0, 65.0), 1),
        "outdoor_context": weather,
        "sent_at": datetime.now(timezone.utc).isoformat(),
    }


def post_payload(payload: dict) -> tuple[int, dict]:
    body_bytes = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url=POST_URL,
        data=body_bytes,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as response:
        parsed = json.loads(response.read().decode("utf-8"))
        return response.status, parsed.get("json", {})


if __name__ == "__main__":
    weather = fetch_outdoor_weather()
    combined_payload = build_telemetry_payload(weather)
    status, received = post_payload(combined_payload)

    print(f"HTTP Status: {status}")
    print("Combined Telemetry Sent & Echoed:")
    print(json.dumps(received, indent=2))
