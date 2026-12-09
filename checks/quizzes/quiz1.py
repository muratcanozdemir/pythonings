import inspect

from helpers import references


def test_words_is_lazy(ex):
    assert inspect.isgeneratorfunction(ex.words)
    stream = ex.words(iter(["A b", "c"]))
    assert next(stream) == "a"


def test_report(ex):
    lines = (line for line in ["the cat", "The hat", "a cat the"])
    assert ex.word_report(lines, 2) == [("the", 3), ("cat", 2)]
    assert "Counter" in references(ex, "word_report")
