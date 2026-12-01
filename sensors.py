import serial
import random
import time
from abc import ABC, abstractmethod


# Base class
class Sensor(ABC):

    @abstractmethod
    def read_distance(self):
        pass

    def is_available(self):
        return True


# Real sensor connected through Arduino
class UltrasonicSensor(Sensor):

    def __init__(self, port, baud_rate=9600):
        self.port = port
        self.baud_rate = baud_rate
        self.connection = None

    def send_command(self, command):
    

        if self.connection is None or not self.connection.is_open:
            print("Cannot send command: Arduino is not connected.")
            return False

        try:
            message = command + "\n"
            self.connection.write(message.encode("utf-8"))
            return True

        except serial.SerialException as error:
            print(f"Failed to send command: {error}")
            return False

    def connect(self):
        try:
            self.connection = serial.Serial(
                self.port,
                self.baud_rate,
                timeout=2
            )

            # Some Arduino boards reset when the serial
            # connection is opened.
            time.sleep(2)

            # Clear any messages buffered during startup.
            self.connection.reset_input_buffer()

            print(f"Connected to Arduino on {self.port}")
            return True

        except serial.SerialException as error:
            print(f"Could not connect to Arduino: {error}")
            return False

    def read_distance(self):
        if self.connection is None or not self.connection.is_open:
            return None

        try:
            line = self.connection.readline().decode(
                "utf-8",
                errors="ignore"
            ).strip()

            if not line.startswith("DIST:"):
                return None

            value = line.split(":", 1)[1]

            if value == "ERR":
                return None

            distance = float(value)

            # Validate the measurement.
            if not 2 <= distance <= 400:
                return None

            return distance

        except (ValueError, serial.SerialException):
            return None

    def is_available(self):
        return (
            self.connection is not None
            and self.connection.is_open
        )

    def close(self):
        if self.connection and self.connection.is_open:
            self.connection.close()
            print("Arduino connection closed.")


# Simulated sensor for testing without hardware
class SimulatedSensor(Sensor):

    def __init__(self):
        self.readings = [
            35, 32, 28, 22, 18,
            17, 18, 19, 30, 35
        ]

        self.index = 0

    def read_distance(self):
        # Return the next test reading.
        distance = self.readings[self.index]

        self.index += 1

        # Repeat the sequence when it ends.
        if self.index >= len(self.readings):
            self.index = 0

        return distance
    dfhgf