from collections.abc import Sequence


def test_sequence_behaviour(ex):
    deck = ex.Deck("ABC")
    assert isinstance(deck, Sequence)
    assert (len(deck), deck[0], deck[-1]) == (3, "A", "C")
    assert "B" in deck
    assert list(deck) == ["A", "B", "C"]
    assert list(reversed(deck)) == ["C", "B", "A"]
    assert deck.index("B") == 1


def test_slices_are_decks(ex):
    part = ex.Deck("ABC")[1:]
    assert isinstance(part, ex.Deck)
    assert list(part) == ["B", "C"]
