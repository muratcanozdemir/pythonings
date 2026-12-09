class Logger:
    def log(self, msg):
        print("Logger:", msg)


class FileLogger(Logger):
    def log(self, msg):
        print("FileLogger:", msg)
        super().log(msg)


class ConsoleLogger(Logger):
    def log(self, msg):
        print("ConsoleLogger:", msg)
        super().log(msg)


class App(FileLogger, ConsoleLogger):
    pass
