// Smart Study Desk Manager
// Arduino Uno + HC-SR04 + LED + 2-pin buzzer

// ---------------- PIN CONFIGURATION ----------------

const int TRIG_PIN = 9;
const int ECHO_PIN = 10;
const int LED_PIN = 6;
const int BUZZER_PIN = 7;

// ---------------- CONFIGURATION ----------------

const unsigned long SERIAL_BAUD = 9600;
const unsigned long SENSOR_INTERVAL = 200;  // milliseconds
const unsigned long ECHO_TIMEOUT = 30000;   // microseconds

// ---------------- VARIABLES ----------------

unsigned long lastSensorRead = 0;

bool alertActive = false;

String receivedCommand = "";


// ---------------- SETUP ----------------

void setup() {
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);

  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);

  digitalWrite(TRIG_PIN, LOW);

  digitalWrite(LED_PIN, LOW);
  digitalWrite(BUZZER_PIN, LOW);

  Serial.begin(SERIAL_BAUD);

  Serial.println("SYSTEM_READY");
}


// ---------------- DISTANCE MEASUREMENT ----------------

float readDistance() {
  // Ensure the trigger starts LOW
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);

  // Send a 10-microsecond trigger pulse
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  // Measure how long the ECHO pin stays HIGH
  unsigned long duration =
      pulseIn(ECHO_PIN, HIGH, ECHO_TIMEOUT);

  // A duration of zero means no echo was received
  if (duration == 0) {
    return -1.0;
  }

  // Convert echo duration to distance in centimetres
  float distance = duration / 58.0;

  // Basic validity check for the HC-SR04
  if (distance < 2.0 || distance > 400.0) {
    return -1.0;
  }

  return distance;
}


// ---------------- ALERT CONTROL ----------------

void setAlert(bool activate) {
  alertActive = activate;

  digitalWrite(LED_PIN, activate ? HIGH : LOW);
  digitalWrite(BUZZER_PIN, activate ? HIGH : LOW);
}


// ---------------- RECEIVE PYTHON COMMANDS ----------------

void readPythonCommands() {
  while (Serial.available() > 0) {
    char incoming = Serial.read();

    // Each command ends with a newline character
    if (incoming == '\n') {
      receivedCommand.trim();

      if (receivedCommand == "ALERT_ON") {
        setAlert(true);
      }
      else if (receivedCommand == "ALERT_OFF") {
        setAlert(false);
      }

      receivedCommand = "";
    }
    else {
      receivedCommand += incoming;

      // Prevent an unexpectedly long message from filling memory
      if (receivedCommand.length() > 40) {
        receivedCommand = "";
      }
    }
  }
}


// ---------------- MAIN LOOP ----------------

void loop() {
  // Check for commands from Python
  readPythonCommands();

  // Send distance readings at regular intervals
  unsigned long currentTime = millis();

  if (currentTime - lastSensorRead >= SENSOR_INTERVAL) {
    lastSensorRead = currentTime;

    float distance = readDistance();

    if (distance < 0) {
      Serial.println("DIST:ERR");
    }
    else {
      Serial.print("DIST:");
      Serial.println(distance, 1);
    }
  }
}
