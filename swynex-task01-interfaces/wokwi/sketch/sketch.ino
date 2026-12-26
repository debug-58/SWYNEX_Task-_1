#include <Arduino.h>
#include <DHT.h>

#define DHTPIN 15
#define DHTTYPE DHT22
#define POT_PIN 36

DHT dht(DHTPIN, DHTTYPE);

void printCase(const char* tcId, const char* sampleId, const char* ts,
               const char* sensor, const char* valueJson, int threshold,
               const char* status, const char* verdict) {
  Serial.print("[");
  Serial.print(tcId);
  Serial.print("] ");
  Serial.print("{\"sample_id\":\"");
  Serial.print(sampleId);
  Serial.print("\",\"timestamp\":\"");
  Serial.print(ts);
  Serial.print("\",\"sensor\":\"");
  Serial.print(sensor);
  Serial.print("\",\"value\":");
  Serial.print(valueJson);
  Serial.print(",\"threshold\":");
  Serial.print(threshold);
  Serial.print(",\"status\":\"");
  Serial.print(status);
  Serial.print("\"} -> ");
  Serial.println(verdict);
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  delay(800);

  int rawPot = analogRead(POT_PIN);
  float simVoltage = (rawPot / 4095.0f) * 100.0f;
  char vBuf[16];
  dtostrf(simVoltage, 0, 1, vBuf);

  float t = dht.readTemperature();
  char tBuf[16];
  if (isnan(t)) {
    snprintf(tBuf, sizeof(tBuf), "null");
  } else {
    dtostrf(t, 0, 1, tBuf);
  }

  // TC-01: Normal case (virtual ADC voltage in V)
  printCase("TC-01", "SAMPLE-0001", "2026-01-01T08:00:00Z",
            "voltage", vBuf, 60, "open", "PASS_NORMAL");

  // TC-02: Missing/null value case (preserved as null, never coerced to 0)
  printCase("TC-02", "SAMPLE-0099", "2026-01-02T08:00:00Z",
            "temperature", "null", 56, "pending", "FLAG_NULL_VALUE");

  // TC-03: Constraint violation (unknown sensor + negative value + invalid status)
  printCase("TC-03", "SAMPLE-0100", "2026-01-02T09:00:00Z",
            "pressure", "-5", 50, "unknown", "FAIL_CONSTRAINT");

  // Live virtual DHT22 sensor check
  Serial.print("[LIVE_DHT22] temperature_C=");
  Serial.println(tBuf);
}

void loop() {}
