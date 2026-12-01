# Smart Study Desk Manager

A hardware-based study posture monitoring system built using Arduino, an ultrasonic sensor, and Python. The system monitors the user's distance from the study desk and provides visual and audio alerts when the user sits too close for a sustained period.

## Overview

Smart Study Desk Manager is designed to encourage better sitting posture during study sessions.

An HC-SR04 ultrasonic sensor measures the distance between the user and the desk. The Arduino sends distance readings to a Python application through USB serial communication.

The Python application processes the readings, monitors study sessions, and controls the Arduino's LED and buzzer alerts. A Tkinter graphical user interface provides an easy way to connect the hardware, start or stop monitoring, and view distance readings.

## Features

- Real-time distance measurement using an HC-SR04 ultrasonic sensor
- Arduino-to-Python serial communication
- Configurable distance threshold
- LED and buzzer alerts when the user sits too close
- Warning delay to avoid immediate alerts
- GUI-based Arduino connection and monitoring controls
- Study session start and stop functionality
- Session duration and warning count tracking
- CSV-based study session history

## Hardware Components

| Component | Purpose |
|---|---|
| Arduino Uno | Microcontroller and hardware control |
| HC-SR04 Ultrasonic Sensor | Measures distance |
| LED | Visual warning |
| 220–330 Ω Resistor | Limits LED current |
| 2-pin Buzzer | Audio warning |
| Breadboard | Circuit connections |
| Jumper Wires | Component connections |
| USB Cable | Arduino power and serial communication |

## Circuit Connections

### HC-SR04 Ultrasonic Sensor

| HC-SR04 Pin | Arduino Pin |
|---|---|
| VCC | 5V |
| GND | GND |
| TRIG | D9 |
| ECHO | D10 |

### LED

| LED Connection | Arduino Pin |
|---|---|
| Anode (+) through resistor | D6 |
| Cathode (-) | GND |

### Buzzer

| Buzzer Connection | Arduino Pin |
|---|---|
| Positive (+) | D7 |
| Negative (-) | GND |

**Important:** Check the buzzer's voltage and current specifications before connecting it directly to an Arduino pin. Use a transistor driver if the buzzer requires more current than the pin can safely provide.

All components must share a common ground.

## Software and Technologies

- Python
- C++ / Arduino
- Arduino IDE
- Tkinter
- PySerial
- CSV
- Object-Oriented Programming

## Project Structure

```text
Smart-Study-Desk-Manager-Hardware/
│
├── main.py
├── gui.py
├── sensors.py
├── alerts.py
├── study_manager.py
├── study_session.py
├── session_logger.py
│
├── data/
│   └── session_history.csv
│
├── oops_proj_arduinocoode/
│   └── smart_study_desk.ino
│
└── README.md
```

### Python Files

| File | Description |
|---|---|
| `main.py` | Application entry point |
| `gui.py` | Tkinter graphical user interface |
| `sensors.py` | Sensor abstraction and Arduino serial communication |
| `alerts.py` | Alert device classes for LED and buzzer |
| `study_manager.py` | Study monitoring and warning logic |
| `study_session.py` | Study session timing and warning tracking |
| `session_logger.py` | Saves session history to CSV |

## Object-Oriented Design

The project demonstrates several Object-Oriented Programming concepts:

- **Abstraction:** The sensor and alert base classes define common interfaces.
- **Encapsulation:** Study session information is managed through class methods.
- **Inheritance:** Concrete sensor and alert classes extend their respective base classes.
- **Polymorphism:** Different sensor and alert implementations can be used through common interfaces.
- **Composition:** The study manager uses sensor, alert, and logger objects to coordinate the system.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shauryabhadauria30/Smart-Study-Desk-Manager-Hardware-.git
```

Navigate to the project directory:

```bash
cd Smart-Study-Desk-Manager-Hardware-
```

### 2. Install Python

Install Python 3 from the official Python website:

https://www.python.org/downloads/

During installation on Windows, enable **Add Python to PATH**.

### 3. Install PySerial

Open a terminal in the project directory and run:

```bash
python -m pip install pyserial
```

Tkinter is included with most standard Windows Python installations.

### 4. Upload the Arduino Code

1. Open Arduino IDE.
2. Open the Arduino sketch inside `oops_proj_arduinocoode/`.
3. Connect the Arduino through USB.
4. Select the correct Arduino board.
5. Select the correct COM port.
6. Upload the sketch.

The Arduino and Python application communicate at **9600 baud**.

### 5. Identify the Arduino COM Port

In Arduino IDE, go to:

`Tools → Port`

Note the port assigned to your Arduino, such as `COM3` or `COM4`.

Close the Arduino Serial Monitor before starting the Python application.

## Running the Application

Run the application from the project directory:

```bash
python main.py
```

The graphical interface will open.

### Using the GUI

1. Enter the Arduino COM port.
2. Click **Connect**.
3. Enter the warning distance threshold.
4. Click **Start Monitoring**.
5. Maintain a comfortable distance from the sensor.
6. Move closer to the sensor to test the warning system.
7. Click **Stop Monitoring** to end the study session.

The LED and buzzer activate when the user remains closer than the configured threshold for the warning delay.

## Session History

Completed study sessions are saved in:

```text
data/session_history.csv
```

The log stores information such as:

- Session start time
- Session end time
- Session duration
- Number of warnings

The CSV file can be opened using Microsoft Excel, Google Sheets, or any text editor.

## Troubleshooting

### Arduino connection fails

- Check that the Arduino is connected through USB.
- Verify the correct COM port.
- Close Arduino IDE Serial Monitor and Serial Plotter.
- Ensure no other application is using the Arduino's serial port.

### No distance readings

- Check the HC-SR04 wiring.
- Ensure the Arduino sketch is uploaded.
- Verify that Python and Arduino use the same baud rate.
- Check whether the sensor is receiving a clear reflection.

### LED or buzzer does not activate

- Check the LED polarity and resistor.
- Check the buzzer wiring and specifications.
- Verify that the Arduino sketch recognizes `ALERT_ON` and `ALERT_OFF`.
- Ensure the Arduino and Python command protocol matches.

## Future Improvements

- Configurable warning delay through the GUI
- Study session statistics and visual charts
- Improved GUI design and themes
- Break reminders and focus tracking
- Exportable study reports

## Project

Developed as an Object-Oriented Programming lab project to demonstrate the integration of Python software with Arduino-based hardware.