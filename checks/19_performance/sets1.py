class Counted:
    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return hash(self.value)

    def __eq__(self, other):
        Counted.comparisons += 1
        return self.value == other.value


def test_result(ex):
    assert ex.common([3, 1, 3, 2, 5], [2, 3, 3]) == [3, 2]


def test_linear(ex):
    a = [Counted(n) for n in range(500)]
    b = [Counted(n) for n in range(500)]
    assert len(ex.common(a, b)) == 500
    assert Counted.comparisons < 5000, f"{Counted.comparisons} comparisons: still quadratic"
