/*
  Experimento acústico — massa igual, material diferente.
  Multi-frequência, compatível com scripts/coletar_arduino.py.

  Protocolo serial:
    PC envia: "material_key,freq_hz\n"   (ex.: "isopor,1000\n")
    Arduino responde: "material_key,freq_hz,media_adc,amplitude_pp\n"

  Hardware:
    - Buzzer piezo em D9 (tone())
    - Sensor de som KY-038 saída analógica em A0
*/

const int BUZZER_PIN = 9;
const int SENSOR_PIN = A0;
const int NUM_SAMPLES = 200;
const int STABILIZE_MS = 300;

void setup() {
  Serial.begin(9600);
  pinMode(BUZZER_PIN, OUTPUT);
}

void loop() {
  if (Serial.available() > 0) {
    String line = Serial.readStringUntil('\n');
    line.trim();

    int sep = line.indexOf(',');
    if (sep < 0) {
      Serial.println("ERR:formato");
      return;
    }

    String materialKey = line.substring(0, sep);
    int freqHz = line.substring(sep + 1).toInt();
    if (freqHz < 20 || freqHz > 20000) {
      Serial.println("ERR:freq_invalida");
      return;
    }

    tone(BUZZER_PIN, freqHz);
    delay(STABILIZE_MS);

    long soma = 0;
    int minVal = 1023;
    int maxVal = 0;

    for (int i = 0; i < NUM_SAMPLES; i++) {
      int v = analogRead(SENSOR_PIN);
      soma += v;
      if (v < minVal) minVal = v;
      if (v > maxVal) maxVal = v;
      delayMicroseconds(500);
    }

    noTone(BUZZER_PIN);

    int media = soma / NUM_SAMPLES;
    int amplitude = maxVal - minVal;

    Serial.print(materialKey);
    Serial.print(",");
    Serial.print(freqHz);
    Serial.print(",");
    Serial.print(media);
    Serial.print(",");
    Serial.println(amplitude);
  }
}
