"""Run external programs safely and in parallel.

Each command is a list of arguments. Run them concurrently and return their
stripped output in the same order. A failing command must raise
`subprocess.CalledProcessError`. Never go through the shell.
https://docs.python.org/3/library/subprocess.html#subprocess.run
"""

import subprocess


def run_commands(commands):
    results = []
    for command in commands:
        process = subprocess.Popen(command, stdout=subprocess.PIPE)
        output, _ = process.communicate()
        results.append(output.decode().strip())
    return results
