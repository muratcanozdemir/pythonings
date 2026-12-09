import subprocess
from concurrent.futures import ThreadPoolExecutor


def _run(command):
    process = subprocess.run(command, capture_output=True, text=True, check=True)
    return process.stdout.strip()


def run_commands(commands):
    if not commands:
        return []
    with ThreadPoolExecutor(max_workers=len(commands)) as pool:
        return list(pool.map(_run, commands))
