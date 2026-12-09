import time
from concurrent.futures import ThreadPoolExecutor


def test_no_lost_updates(ex):
    account = ex.Account(on_read=lambda: time.sleep(0.002))
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(account.deposit, [1] * 50))
    assert account.balance == 50
