"""Unit tests for longest increasing subsequence."""
import random
from itertools import combinations

from algorithms.dynamic.lis import lis_length, longest_increasing_subsequence


def _is_strictly_increasing_subsequence(sub, arr):
    it = iter(arr)
    in_order = all(any(x == y for y in it) for x in sub)
    return in_order and all(a < b for a, b in zip(sub, sub[1:]))


def _brute_force_length(arr):
    best = 0
    for r in range(len(arr) + 1):
        for idx in combinations(range(len(arr)), r):
            vals = [arr[i] for i in idx]
            if all(a < b for a, b in zip(vals, vals[1:])):
                best = max(best, r)
    return best


def test_empty():
    assert lis_length([]) == 0
    assert longest_increasing_subsequence([]) == []


def test_single_element():
    assert lis_length([7]) == 1
    assert longest_increasing_subsequence([7]) == [7]


def test_sorted_and_reversed():
    assert longest_increasing_subsequence([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert lis_length([4, 3, 2, 1]) == 1


def test_duplicates_are_not_strictly_increasing():
    assert lis_length([2, 2, 2, 2]) == 1
    assert longest_increasing_subsequence([1, 2, 2, 3]) in ([1, 2, 3],)


def test_classic_example():
    arr = [10, 9, 2, 5, 3, 7, 101, 18]
    assert lis_length(arr) == 4
    sub = longest_increasing_subsequence(arr)
    assert len(sub) == 4
    assert _is_strictly_increasing_subsequence(sub, arr)


def test_works_with_strings_and_negatives():
    assert lis_length(["b", "a", "c", "d"]) == 3
    assert lis_length([-5, -10, -3, -1]) == 3


def test_random_against_brute_force():
    rng = random.Random(1234)
    for _ in range(200):
        arr = [rng.randint(-5, 5) for _ in range(rng.randint(0, 9))]
        expected = _brute_force_length(arr)
        assert lis_length(arr) == expected
        sub = longest_increasing_subsequence(arr)
        assert len(sub) == expected
        assert _is_strictly_increasing_subsequence(sub, arr)
