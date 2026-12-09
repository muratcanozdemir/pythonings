import asyncio
import threading


def test_runs_off_the_loop(ex):
    barrier = threading.Barrier(3, timeout=2)

    def work(item):
        barrier.wait()  # needs three threads at once
        return item * 2

    assert asyncio.run(ex.run_blocking(work, [1, 2, 3])) == [2, 4, 6]
