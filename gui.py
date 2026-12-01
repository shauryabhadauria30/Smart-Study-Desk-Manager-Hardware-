
import tkinter as tk
from tkinter import ttk, messagebox
import serial
import os
from pathlib import Path

from sensors import UltrasonicSensor
from alerts import LEDAlert
from study_manager import StudyDeskManager
from session_logger import SessionLogger


class StudyDeskGUI:

    def __init__(self, root):
        self.root = root

        self.root.title("Smart Study Desk Manager")
        self.root.geometry("500x620")
        self.root.minsize(500, 620)
        self.root.resizable(False, False)

        # Existing project components
        self.sensor = None
        self.manager = None
        self.logger = SessionLogger()

        # Application state
        self.connected = False
        self.monitoring = False

        # Create GUI
        self.create_widgets()

        # Handle window closing
        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close_app
        )

    # --------------------------------
    # GUI WIDGETS
    # --------------------------------

    def create_widgets(self):

        title = ttk.Label(
            self.root,
            text="SMART STUDY DESK MANAGER",
            font=("Arial", 16, "bold")
        )
        title.pack(pady=15)

        # Arduino connection section

        connection_frame = ttk.LabelFrame(
            self.root,
            text="Arduino Connection",
            padding=10
        )
        connection_frame.pack(
            fill="x",
            padx=20,
            pady=5
        )

        ttk.Label(
            connection_frame,
            text="Port:"
        ).grid(
            row=0,
            column=0,
            padx=5
        )

        self.port_entry = ttk.Entry(
            connection_frame,
            width=15
        )
        self.port_entry.insert(0, "COM3")
        self.port_entry.grid(
            row=0,
            column=1,
            padx=5
        )

        self.connect_button = ttk.Button(
            connection_frame,
            text="Connect",
            command=self.connect_arduino
        )
        self.connect_button.grid(
            row=0,
            column=2,
            padx=5
        )

        self.connection_label = ttk.Label(
            connection_frame,
            text="Not connected"
        )
        self.connection_label.grid(
            row=1,
            column=0,
            columnspan=3,
            pady=8
        )

        # Distance monitoring section

        distance_frame = ttk.LabelFrame(
            self.root,
            text="Distance Monitoring",
            padding=15
        )
        distance_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        self.distance_label = ttk.Label(
            distance_frame,
            text="-- cm",
            font=("Arial", 26, "bold")
        )
        self.distance_label.pack(pady=5)

        # Warning threshold

        threshold_frame = ttk.Frame(distance_frame)
        threshold_frame.pack(pady=8)

        ttk.Label(
            threshold_frame,
            text="Warning threshold (cm):"
        ).pack(
            side="left",
            padx=5
        )

        self.threshold_entry = ttk.Entry(
            threshold_frame,
            width=8
        )
        self.threshold_entry.insert(0, "25")
        self.threshold_entry.pack(side="left")

        # Study status

        self.status_label = ttk.Label(
            self.root,
            text="Status: Waiting to connect",
            font=("Arial", 11, "bold")
        )
        self.status_label.pack(pady=10)

        self.alert_label = ttk.Label(
            self.root,
            text="Hardware alert: OFF"
        )
        self.alert_label.pack(pady=5)

        # Start and stop buttons

        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=15)

        self.start_button = ttk.Button(
            button_frame,
            text="Start Monitoring",
            command=self.start_monitoring
        )
        self.start_button.grid(
            row=0,
            column=0,
            padx=8
        )

        self.stop_button = ttk.Button(
            button_frame,
            text="Stop Monitoring",
            command=self.stop_monitoring
        )
        self.stop_button.grid(
            row=0,
            column=1,
            padx=8
        )

        # View session history button

        self.history_button = ttk.Button(
            button_frame,
            text="View Session History",
            command=self.open_session_history
        )

        self.history_button.grid(
            row=1,
            column=0,
            columnspan=2,
            pady=8
        )

        self.stop_button.config(state="disabled")

        note = ttk.Label(
            self.root,
            text="Keep the Arduino connected through USB.",
            font=("Arial", 9)
        )
        note.pack(pady=10)

    # --------------------------------
    # CONNECT ARDUINO
    # --------------------------------

    def connect_arduino(self):

        port = self.port_entry.get().strip()

        if not port:
            messagebox.showerror(
                "Error",
                "Please enter the Arduino port."
            )
            return

        try:
            self.sensor = UltrasonicSensor(
                port=port,
                baud_rate=9600
            )

            connected = self.sensor.connect()

            if not connected:
                self.sensor = None
                return

            # Use the existing project manager.
            # The same sensor connection controls
            # both distance readings and alerts.

            self.manager = StudyDeskManager(
                sensor=self.sensor,
                alerts=[LEDAlert(self.sensor)],
                logger=self.logger,
                threshold=25.0,
                warning_delay=2.0
            )

            self.connected = True

            self.connection_label.config(
                text=f"Connected to {port}"
            )

            self.connect_button.config(
                state="disabled"
            )

            self.port_entry.config(
                state="disabled"
            )

            self.status_label.config(
                text="Status: Connected. Ready to start."
            )

            self.root.after(
                2000,
                self.read_sensor
            )

        except serial.SerialException as error:

            messagebox.showerror(
                "Connection Error",
                str(error)
            )

            if self.sensor is not None:
                self.sensor.close()
                self.sensor = None

    # --------------------------------
    # START MONITORING
    # --------------------------------

    def start_monitoring(self):

        
        if not self.connected or self.manager is None:
            messagebox.showwarning(
                "Warning",
                "Connect Arduino first."
            )
            return

        # Validate threshold

        try:
            threshold = float(
                self.threshold_entry.get()
            )

            if threshold <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Threshold",
                "Enter a positive number."
            )
            return

        # Update the existing manager's threshold

        self.manager.threshold = threshold

        # Start the existing study session

        self.manager.start_session()

        

        self.monitoring = True

        

        self.start_button.config(
            state="disabled"
        )

        self.stop_button.config(
            state="normal"
        )

        self.status_label.config(
            text="Status: Monitoring..."
        )

    # --------------------------------
    # STOP MONITORING
    # --------------------------------

    def stop_monitoring(self):

        self.monitoring = False

        if self.manager is not None:

            # This stops alerts and saves the session
            # through the existing SessionLogger.

            if (
                self.manager.session is not None
                and self.manager.session.is_active()
            ):
                self.manager.stop_session()

        self.status_label.config(
            text="Status: Monitoring stopped"
        )

        self.alert_label.config(
            text="Hardware alert: OFF"
        )

        self.start_button.config(
            state="normal"
        )

        self.stop_button.config(
            state="disabled"
        )

    # --------------------------------
    # READ SENSOR AND UPDATE GUI
    # --------------------------------


    def open_session_history(self):

        # Locate the CSV file inside the project folder
        project_folder = Path(__file__).resolve().parent

        history_file = (
            project_folder
            / "data"
            / "session_history.csv"
        )

        # Check whether the file exists
        if not history_file.exists():

            messagebox.showinfo(
                "Session History",
                "No session history found yet.\n"
                "Complete a study session first."
            )

            return

        # Open the CSV using the default Windows application
        try:
            os.startfile(str(history_file))

        except OSError as error:

            messagebox.showerror(
                "Error",
                f"Could not open session history:\n{error}"
            )

    
    def read_sensor(self):

        if not self.connected or self.sensor is None:
            return

        try:

            # If a study session is active, let the
            # existing manager process the reading.

            if self.monitoring and self.manager is not None:

                self.manager.process_reading()

                distance = self.manager.last_distance

            else:

                # When monitoring is not active,
                # still display live sensor readings.

                distance = self.sensor.read_distance()

            # Update the distance display

            if distance is not None:

                self.distance_label.config(
                    text=f"{distance:.1f} cm"
                )

                # Update status only during monitoring

                if self.monitoring and self.manager is not None:

                    if distance < self.manager.threshold:

                        self.status_label.config(
                            text="Too close! Please sit back."
                        )

                    else:

                        self.status_label.config(
                            text="Normal study position"
                        )

                    # Update hardware alert status

                    if self.manager.alert_active:

                        self.alert_label.config(
                            text="Hardware alert: ON"
                        )

                    else:

                        self.alert_label.config(
                            text="Hardware alert: OFF"
                        )

        except (
            ValueError,
            serial.SerialException
        ) as error:

            self.stop_monitoring()

            messagebox.showerror(
                "Reading Error",
                str(error)
            )

        finally:

            # Always schedule the next reading.
            # A missing or invalid reading must not
            # stop the GUI's sensor polling loop.

            if self.connected:
                self.root.after(
                    200,
                    self.read_sensor
                )


    # --------------------------------
    # CLOSE APPLICATION
    # --------------------------------

    def close_app(self):

        self.monitoring = False

        try:

            if self.manager is not None:

                if (
                    self.manager.session is not None
                    and self.manager.session.is_active()
                ):
                    self.manager.stop_session()

            if self.sensor is not None:
                self.sensor.close()

        except serial.SerialException as error:

            print(
                "Error closing Arduino connection:",
                error
            )

        self.root.destroy()


# --------------------------------
# MAIN PROGRAM
# --------------------------------

if __name__ == "__main__":

    root = tk.Tk()

    app = StudyDeskGUI(root)

    root.mainloop()
