"""Cooperative multiple inheritance.

`App().log("hi")` should run every logger exactly once, in this order: FileLogger,
ConsoleLogger, Logger. Two classes forget to pass the call along.
https://docs.python.org/3/howto/mro.html
"""


class Logger:
    def log(self, msg):
        print("Logger:", msg)


class FileLogger(Logger):
    def log(self, msg):
        print("FileLogger:", msg)
        Logger.log(self, msg)


class ConsoleLogger(Logger):
    def log(self, msg):
        print("ConsoleLogger:", msg)


class App(FileLogger, ConsoleLogger):
    pass
