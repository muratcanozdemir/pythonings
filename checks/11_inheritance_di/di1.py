from typing import is_protocol


def test_injected_fetcher(ex):
    service = ex.DataService(fetcher=lambda url: f"fake {url}")
    assert service.get_data("u") == "FAKE U"


def test_default_still_works(ex):
    assert ex.DataService().get_data("u") == "REAL DATA FROM U"


def test_protocol(ex):
    assert is_protocol(getattr(ex, "Fetcher", object)), "define a Fetcher protocol"
