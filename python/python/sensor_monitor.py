
import serial
import requests
import time

# Change COM3 to your Arduino port.
arduino = serial.Serial("COM3", 9600, timeout=1)

DASHBOARD_URL = "http://127.0.0.1:5000/alert"

while True:

    try:

        data = arduino.readline().decode(
            "utf-8", errors="ignore"
        ).strip()

        if not data:
            continue

        print("Sensor reading:", data)

        values = {}

        for item in data.split(","):

            key, value = item.split(":")

            values[key] = float(value)

        distance = values["Distance"]
        ir_value = values["IR"]

        alert = "Normal"

        if distance > 0 and distance < 10:
            alert = "Obstacle detected"

        elif ir_value == 0:
            alert = "IR sensor triggered"

        if alert != "Normal":

            payload = {
                "alert": alert,
                "distance": distance,
                "ir": ir_value
            }

            requests.post(
                DASHBOARD_URL,
                json=payload,
                timeout=3
            )

            print("ALERT:", alert)

        time.sleep(1)

    except Exception as error:
        print("Error:", error)
        time.sleep(2)
        
