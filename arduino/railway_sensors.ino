#define TRIG_PIN 9
#define ECHO_PIN 10
#define IR_PIN 7

long duration;
float distance;

void setup() {
  Serial.begin(9600);

  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(IR_PIN, INPUT);
}

void loop() {

  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);

  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);

  digitalWrite(TRIG_PIN, LOW);

  duration = pulseIn(ECHO_PIN, HIGH, 30000);

  distance = duration * 0.0343 / 2;

  int irValue = digitalRead(IR_PIN);

  Serial.print("Distance:");
  Serial.print(distance);

  Serial.print(",IR:");
  Serial.println(irValue);

  delay(1000);
}
