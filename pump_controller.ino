// Automatic cup filler - Arduino side.
// Receives a fill time in milliseconds over serial (e.g. "4000\n"),
// runs the pump through the relay for that long, then replies "done".


const int RELAY_PIN = 7;
const unsigned long MAX_FILL_MS = 1000000;   // safety cap - pump never runs longer than this
const bool RELAY_ACTIVE_LOW = false;       // most blue relay modules are active-LOW.
                                          // If the pump runs at power-up, flip this to false.


void pumpOn()  { digitalWrite(RELAY_PIN, RELAY_ACTIVE_LOW ? LOW : HIGH); }
void pumpOff() { digitalWrite(RELAY_PIN, RELAY_ACTIVE_LOW ? HIGH : LOW); }


void setup() {
  pumpOff();                    // set OFF level before enabling the pin
  pinMode(RELAY_PIN, OUTPUT);
  pumpOff();
  Serial.begin(9600);
  Serial.setTimeout(50);
  Serial.println("ready");
}


void loop() {
  if (Serial.available() > 0) {
    long ms = Serial.parseInt();
    while (Serial.available() > 0) Serial.read();   // clear the rest of the line


    if (ms > 0) {
      if (ms > (long)MAX_FILL_MS) ms = MAX_FILL_MS;
      Serial.print("pumping ");
      Serial.print(ms);
      Serial.println(" ms");


      pumpOn();
      delay(ms);
      pumpOff();


      Serial.println("done");
    }
  }
}
