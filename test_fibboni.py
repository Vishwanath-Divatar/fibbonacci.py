import pytest
from fibboni import get_fibb
def test_fibb_sum():
    n = 5
    fib_series = get_fibb(n)
    expected_sum = 7
    assert sum(fib_series) == expected_sum
    