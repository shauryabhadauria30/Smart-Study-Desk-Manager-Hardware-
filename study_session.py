from datetime import datetime


class StudySession:

    def __init__(self):
        self.__start_time = None
        self.__end_time = None
        self.__warning_count = 0

    def start(self):
        self.__start_time = datetime.now()
        self.__end_time = None
        self.__warning_count = 0

    def end(self):
        if self.__start_time is not None:
            self.__end_time = datetime.now()

    def record_warning(self):
        self.__warning_count += 1

    def get_duration(self):
        if self.__start_time is None:
            return 0

        end = self.__end_time or datetime.now()

        return (end - self.__start_time).total_seconds()

    def get_warning_count(self):
        return self.__warning_count

    def get_start_time(self):
        return self.__start_time

    def get_end_time(self):
        return self.__end_time

    def is_active(self):
        return (
            self.__start_time is not None
            and self.__end_time is None
        )