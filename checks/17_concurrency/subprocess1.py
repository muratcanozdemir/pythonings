import subprocess
import sys
import time

import pytest


def python(code):
    return [sys.executable, "-c", code]


def test_order_and_parallelism(ex):
    slow = "import time; time.sleep(1); print({})"
    start = time.perf_counter()
    assert ex.run_commands([python(slow.format(n)) for n in range(4)]) == ["0", "1", "2", "3"]
    assert time.perf_counter() - start < 3.5, "the commands ran one after another"


def test_failure_raises(ex):
    with pytest.raises(subprocess.CalledProcessError):
        ex.run_commands([python("raise SystemExit(1)")])


def test_empty(ex):
    assert ex.run_commands([]) == []
