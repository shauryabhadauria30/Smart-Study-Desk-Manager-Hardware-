import time
from study_session import StudySession


class StudyDeskManager:

    def __init__(
        self,
        sensor,
        alerts,
        logger,
        threshold=25.0,
        warning_delay=2.0
    ):
        self.sensor = sensor
        self.alerts = alerts
        self.logger = logger

        self.threshold = threshold
        self.warning_delay = warning_delay
        self.last_distance = None

        self.session = None

        self.too_close_since = None
        self.alert_active = False

    def start_session(self):
        if self.session is not None and self.session.is_active():
            print("A study session is already running.")
            return

        self.session = StudySession()
        self.session.start()

        self.too_close_since = None
        self.alert_active = False

        for alert in self.alerts:
            alert.deactivate()

        print("\nStudy session started.")

    def stop_session(self):
        if self.session is None or not self.session.is_active():
            print("No active session.")
            return

        self.session.end()

        for alert in self.alerts:
            alert.deactivate()

        self.alert_active = False
        self.too_close_since = None

        self.logger.save_session(self.session)

        print("Study session stopped.")
        print(
            f"Duration: {self.session.get_duration():.1f} seconds"
        )
        print(
            f"Warnings: {self.session.get_warning_count()}"
        )

    def process_reading(self):
        print("DEBUG: process_reading() called")
        if self.session is None or not self.session.is_active():
            return

        distance = self.sensor.read_distance()
        self.last_distance = distance

        if distance is None:
            # Don't treat invalid data as a genuine distance.
            self.too_close_since = None

            if self.alert_active:
                self.deactivate_alerts()

            print("Invalid sensor reading.")
            return

        print(f"Distance: {distance:.1f} cm")

        if distance < self.threshold:

            if self.too_close_since is None:
                self.too_close_since = time.monotonic()

            elapsed = time.monotonic() - self.too_close_since

            if (
                elapsed >= self.warning_delay
                and not self.alert_active
            ):
                self.activate_alerts()

        else:
            self.too_close_since = None

            if self.alert_active:
                self.deactivate_alerts()

    def activate_alerts(self):
        for alert in self.alerts:
            alert.activate()

        self.alert_active = True

        if self.session is not None:
            self.session.record_warning()

        print("WARNING: Distance is below the threshold!")

    def deactivate_alerts(self):
        for alert in self.alerts:
            alert.deactivate()

        self.alert_active = False
        print("Alerts deactivated.")