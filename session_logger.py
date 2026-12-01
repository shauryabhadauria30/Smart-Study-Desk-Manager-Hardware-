import csv
from pathlib import Path
from datetime import datetime


class SessionLogger:

    def __init__(self, filename="data/session_history.csv"):
        self.filename = Path(filename)

        # Create the data folder if it doesn't exist.
        self.filename.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Add column headings when the file is new.
        if not self.filename.exists():
            with open(
                self.filename,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Start Time",
                    "End Time",
                    "Duration (seconds)",
                    "Warnings"
                ])

    def save_session(self, session):
        start = session.get_start_time()
        end = session.get_end_time()

        if start is None or end is None:
            return

        with open(
            self.filename,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                start.strftime("%Y-%m-%d %H:%M:%S"),
                end.strftime("%Y-%m-%d %H:%M:%S"),
                round(session.get_duration(), 2),
                session.get_warning_count()
            ])

        print(f"Session saved to {self.filename}")