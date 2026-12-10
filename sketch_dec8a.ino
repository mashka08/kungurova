const int potPin = A0;
const int pumpPin = 13;

int sensorValue = 0;
int distance = 0;
String inputString = "";
bool stringComplete = false;

void setup() {
  Serial.begin(9600);
  pinMode(pumpPin, OUTPUT);
  digitalWrite(pumpPin, LOW);
}

void loop() {
  sensorValue = analogRead(potPin);
  distance = map(sensorValue, 0, 1023, 40, 0);
  Serial.println(distance);
  
  if (stringComplete) {
    inputString.trim();
    if (inputString == "PUMP_ON") {
      digitalWrite(pumpPin, HIGH);
    } else if (inputString == "PUMP_OFF") {
      digitalWrite(pumpPin, LOW);
    }
    inputString = "";
    stringComplete = false;
  }
  
  delay(1000);
}

void serialEvent() {
  while (Serial.available()) {
    char inChar = (char)Serial.read();
    if (inChar == '\n') {
      stringComplete = true;
    } else {
      inputString += inChar;
    }
  }
}
