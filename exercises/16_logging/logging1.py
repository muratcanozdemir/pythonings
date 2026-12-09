"""Replace print-debugging and silent failure with logging.

`divide` must return None only for division by zero, and record the failure at
ERROR level with the traceback attached. Other errors must propagate. No prints.
https://docs.python.org/3/howto/logging.html
"""


def divide(a, b):
    try:
        return a / b
    except:
        print("Something went wrong!")
        return None
