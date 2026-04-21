import paho.mqtt.client as mqtt
import time
import json
import random
from datetime import datetime

# Konfiguracja brokera MQTT (Docker -> localhost)
broker = "127.0.0.1"
port = 1883
topic = "telemetry/drones/UAV-01"

# Callback połączenia (debug)
def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print("✅ Połączono z brokerem MQTT")
    else:
        print(f"❌ Błąd połączenia: {rc}")

# Tworzenie klienta
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect

# Połączenie
client.connect(broker, port)
client.loop_start()  # 🔥 KLUCZOWE — bez tego nie działa poprawnie

# Pozycja startowa (Krosno)
lat = 49.6965
lon = 21.7610
alt = 100.0
battery = 100

print("🚁 Rozpoczęcie symulacji UAV (CTRL+C aby zatrzymać)\n")

try:
    while True:
        # Dane telemetryczne
        payload = {
            "drone_id": "UAV-01",
            "location": {              # <--- Zmiana tutaj!
                "lat": lat,
                "lon": lon
            },
            "altitude_m": alt,
            "speed_kmh": round(random.uniform(40.0, 45.0), 1),
            "battery": battery,
            "status": "OK"
        }

        # Wysyłka
        result = client.publish(topic, json.dumps(payload))

        # Debug
        if result.rc == 0:
            print(f"📡 Wysłano: {payload}")
        else:
            print(f"❌ Błąd wysyłki: {result.rc}")

        # Symulacja ruchu
        lat += random.uniform(-0.0002, 0.0002)
        lon += random.uniform(-0.0002, 0.0002)
        alt += random.uniform(-0.5, 0.5)

        # Spadek baterii
        if random.random() < 0.1 and battery > 0:
            battery -= 1

        time.sleep(1)

except KeyboardInterrupt:
    print("\n🛑 Zatrzymano symulację UAV")
    client.loop_stop()
    client.disconnect()