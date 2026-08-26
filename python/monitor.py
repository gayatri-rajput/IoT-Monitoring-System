import csv
import time
from datetime import datetime
import serial

SERIAL_PORT = "COM3"   # Change to your Arduino port
BAUD_RATE = 9600
OUTPUT_FILE = "sensor_data.csv"

def main():
    print("Starting IoT Smart Monitoring System...")
    print("Press Ctrl+C to stop.\n")

    with serial.Serial(
    SERIAL_PORT,
    BAUD_RATE,
    timeout=2
) as ser, open(
    OUTPUT_FILE,
    "a",
    newline=""
) as file:
        writer = csv.writer(file)
        if file.tell() == 0:
            writer.writerow(["timestamp", "temperature_c", "light_adc", "alert"])

        while True:
            raw = ser.readline().decode("utf-8", errors="ignore").strip()
            if not raw:
                continue

            try:
                temp, light, alert = raw.split(",")
                timestamp = datetime.now().isoformat(timespec="seconds")
                writer.writerow([timestamp, float(temp), int(light), int(alert)])
                file.flush()

                status = "ALERT" if int(alert) else "NORMAL"
                print(f"[{timestamp}] Temp: {float(temp):5.2f} °C | "
                      f"Light: {int(light):4d} | {status}")
            except ValueError:
                print(f"Ignoring malformed packet: {raw}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
    except serial.SerialException as exc:
        print(f"Serial connection error: {exc}")
