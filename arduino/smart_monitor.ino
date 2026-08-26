// IoT Smart Monitoring System
// Temperature sensor -> A0, LDR -> A1
// LED alert -> D13, optional buzzer -> D8

const int TEMP_PIN = A0;
const int LDR_PIN = A1;
const int ALERT_LED = 13;
const int BUZZER_PIN = 8;

const float TEMP_ALERT_C = 35.0;
const int LIGHT_LOW = 250;

void setup() {
  Serial.begin(9600);
  pinMode(ALERT_LED, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
}

float readTemperatureC() {
  int raw = analogRead(TEMP_PIN);
  float voltage = raw * (5.0 / 1023.0);
  return voltage * 100.0; // LM35: 10 mV/°C
}

void loop() {
  float temperature = readTemperatureC();
  int light = analogRead(LDR_PIN);

  bool alert = temperature >= TEMP_ALERT_C || light <= LIGHT_LOW;
  digitalWrite(ALERT_LED, alert ? HIGH : LOW);
  digitalWrite(BUZZER_PIN, alert ? HIGH : LOW);

  // CSV protocol consumed by Python
  Serial.print(temperature, 2);
  Serial.print(",");
  Serial.print(light);
  Serial.print(",");
  Serial.println(alert ? 1 : 0);

  delay(1000);
}
