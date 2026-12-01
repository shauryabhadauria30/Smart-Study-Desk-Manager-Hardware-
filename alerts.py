from abc import ABC, abstractmethod


class AlertDevice(ABC):

    @abstractmethod
    def activate(self):
        pass

    @abstractmethod
    def deactivate(self):
        pass


class LEDAlert(AlertDevice):

    def __init__(self, arduino):
        self.arduino = arduino

    def activate(self):
        self.arduino.send_command("ALERT_ON")

    def deactivate(self):
        self.arduino.send_command("ALERT_OFF")


class BuzzerAlert(AlertDevice):

    def __init__(self, arduino):
        self.arduino = arduino

    def activate(self):
        self.arduino.send_command("ALERT_ON")

    def deactivate(self):
        self.arduino.send_command("ALERT_OFF")


# Used only when testing without hardware
class SimulatedAlert(AlertDevice):

    def __init__(self, name):
        self.name = name
        self.active = False

    def activate(self):
        if not self.active:
            print(f"{self.name}: ON")
            self.active = True

    def deactivate(self):
        if self.active:
            print(f"{self.name}: OFF")
            self.active = False