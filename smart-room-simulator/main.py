import random
import time
import csv
from pathlib import Path
from datetime import datetime


def room_status(temperature):
    if temperature > 30:
        return "Turn on cooling"
    elif temperature < 20:
        return "Turn on heating"
    else:
        return "Room is comfortable"

csv_path = Path(__file__).resolve().parent / "readings.csv"

with open(csv_path, "a", newline="") as file:
    writer = csv.writer(file)

    if file.tell() == 0:
        writer.writerow(["Timestamp", "Temperature", "Humidity", "Status"])

    for _ in range(5):
        temperature = random.randint(15, 40)
        humidity = random.randint(30, 80)
        status = room_status(temperature)
        timestamp = datetime.now().isoformat(timespec="seconds")

        writer.writerow([timestamp, temperature, humidity, status])
        file.flush()

        print(f"{timestamp} | {temperature}°C | {humidity}% | {status}")

        time.sleep(3)

print("Readings saved to readings.csv")