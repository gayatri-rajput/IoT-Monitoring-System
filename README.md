# IoT Smart Monitoring System

An Arduino-based environmental monitoring system with a Python monitoring and data-logging application.

## Architecture
`Sensors → Arduino ADC → Serial/USB → Python → CSV + Console Dashboard`

## Hardware
- Arduino Uno/Nano
- Analog temperature sensor (e.g. LM35)
- LDR/photoresistor
- Potentiometer or potentiometer-based test input
- LEDs/buzzer (optional alerts)

## What It Demonstrates
- Embedded C/C++ firmware
- Analog-to-digital conversion
- Sensor interfacing
- Serial communication
- Threshold-based alert logic
- Python data acquisition and logging

## Run
1. Upload `arduino/smart_monitor.ino` to the Arduino.
2. Connect the board through USB.
3. Install Python dependency:
```bash
pip install pyserial
```
4. Update `SERIAL_PORT` in `python/monitor.py`.
5. Run:
```bash
python python/monitor.py
```

The logger writes readings to `sensor_data.csv`.

> Pin mapping can be changed in the Arduino sketch to match your hardware.


### Finding the Arduino COM Port

1. Connect the Arduino through USB.
2. Open Arduino IDE.
3. Go to **Tools → Port**.
4. Note the selected port, for example `COM3`.
5. Set the same port in `python/monitor.py`:

```python
SERIAL_PORT = "COM3"
```
