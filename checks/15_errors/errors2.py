import ast

import pytest
from helpers import contains


def test_all_valid(ex):
    assert ex.validate_all([1, 2]) == [1, 2]
    assert ex.count_invalid([1]) == 0


def test_group(ex):
    with pytest.raises(ExceptionGroup) as info:
        ex.validate_all([1, -2, 3, -4])
    assert [str(error) for error in info.value.exceptions] == ["negative: -2", "negative: -4"]


def test_except_star(ex):
    assert ex.count_invalid([-1, -2, 3]) == 2
    assert contains(ex, "count_invalid", ast.TryStar), "use except*"
