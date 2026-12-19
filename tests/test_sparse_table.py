import random
from functools import reduce
from math import gcd

import pytest

from structures.sparse_table import SparseTable, range_gcd_table


def test_single_element():
    assert SparseTable([5]).query(0, 0) == 5


def test_empty_table_rejects_queries():
    table = SparseTable([])
    assert len(table) == 0
    with pytest.raises(IndexError):
        table.query(0, 0)


@pytest.mark.parametrize("left,right", [(-1, 2), (2, 1), (0, 5), (3, 3)])
def test_invalid_ranges_raise(left, right):
    with pytest.raises(IndexError):
        SparseTable([1, 2, 3]).query(left, right)


def test_min_and_max_match_bruteforce():
    rng = random.Random(3)
    data = [rng.randint(-50, 50) for _ in range(37)]
    low = SparseTable(data, min)
    high = SparseTable(data, max)
    for i in range(len(data)):
        for j in range(i, len(data)):
            assert low.query(i, j) == min(data[i : j + 1])
            assert high.query(i, j) == max(data[i : j + 1])


def test_gcd_table_matches_reduce():
    data = [12, 18, 24, 36, 7, 14, 28]
    table = range_gcd_table(data)
    for i in range(len(data)):
        for j in range(i, len(data)):
            assert table.query(i, j) == reduce(gcd, data[i : j + 1])


def test_power_of_two_sizes():
    data = list(range(16, 0, -1))
    table = SparseTable(data)
    assert table.query(0, 15) == 1
    assert table.query(0, 7) == 9
