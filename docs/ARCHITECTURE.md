# System Architecture

1. **Sensing layer:** LM35 and LDR provide analog signals.
2. **Embedded layer:** Arduino reads ADC values and evaluates alert thresholds.
3. **Transport layer:** Sensor readings are sent as lightweight CSV packets over serial.
4. **Application layer:** Python parses packets, timestamps readings, displays status, and stores data.
5. **Extension path:** The logger can later be replaced/extended with MQTT, SQLite, Flask, or a cloud IoT service.
