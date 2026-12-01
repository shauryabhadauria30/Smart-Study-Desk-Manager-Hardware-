from sensors import UltrasonicSensor, SimulatedSensor
from alerts import LEDAlert, SimulatedAlert
from study_manager import StudyDeskManager
from session_logger import SessionLogger


# Change to True when using the physical Arduino.
USE_HARDWARE = True

# Replace COM4 with your actual Arduino port.
ARDUINO_PORT = "COM3"


def main():

    logger = SessionLogger()

    if USE_HARDWARE:

        sensor = UltrasonicSensor(
            port=ARDUINO_PORT,
            baud_rate=9600
        )

        if not sensor.connect():
            print("Could not start hardware mode.")
            return

        # Arduino currently controls LED and buzzer together.
        alerts = [LEDAlert(sensor)]

    else:

        sensor = SimulatedSensor()

        alerts = [
            SimulatedAlert("LED and buzzer")
        ]

    manager = StudyDeskManager(
        sensor=sensor,
        alerts=alerts,
        logger=logger,
        threshold=25.0,
        warning_delay=2.0
    )

    print("\n===== SMART STUDY DESK MANAGER =====")
    print("1. Start study session")
    print("2. Stop study session")
    print("3. Exit")

    try:
        while True:

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":

                manager.start_session()

                print(
                    "Monitoring started. "
                    "Press Ctrl+C to stop monitoring."
                )

                try:
                    while manager.session.is_active():
                        manager.process_reading()
                        import time
                        time.sleep(0.2)

                except KeyboardInterrupt:
                    manager.stop_session()

            elif choice == "2":
                manager.stop_session()

            elif choice == "3":
                manager.stop_session()
                print("Exiting program.")
                break

            else:
                print("Invalid choice. Enter 1, 2, or 3.")

    finally:
        if USE_HARDWARE:
            sensor.close()


if __name__ == "__main__":
    import tkinter as tk
    from gui import StudyDeskGUI

    root = tk.Tk()
    app = StudyDeskGUI(root)
    root.mainloop()