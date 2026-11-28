"""Unit tests for the Z-algorithm."""
import random

from algorithms.strings.kmp import kmp_search
from algorithms.strings.z_algorithm import z_array, z_search


def naive_z(s: str):
    out = []
    for i in range(len(s)):
        k = 0
        while i + k < len(s) and s[k] == s[i + k]:
            k += 1
        out.append(k)
    return out


def test_z_array_classic():
    assert z_array("aabxaabxcaabxaabxay") == [
        19, 1, 0, 0, 4, 1, 0, 0, 0, 8, 1, 0, 0, 5, 1, 0, 0, 1, 0,
    ]
    assert z_array("aaaa") == [4, 3, 2, 1]
    assert z_array("abc") == [3, 0, 0]


def test_z_array_edge_cases():
    assert z_array("") == []
    assert z_array("a") == [1]


def test_z_array_matches_naive_on_random_strings():
    rng = random.Random(7)
    for _ in range(200):
        s = "".join(rng.choice("ab") for _ in range(rng.randint(0, 25)))
        assert z_array(s) == naive_z(s)


def test_search_basic_and_overlapping():
    assert z_search("abracadabra", "abra") == [0, 7]
    assert z_search("aaaaa", "aa") == [0, 1, 2, 3]
    assert z_search("ababababa", "ababa") == [0, 2, 4]


def test_search_no_match_and_pattern_longer_than_text():
    assert z_search("hello", "world") == []
    assert z_search("ab", "abc") == []
    assert z_search("", "a") == []


def test_search_empty_pattern():
    assert z_search("abc", "") == [0, 1, 2, 3]
    assert z_search("", "") == [0]


def test_search_handles_nul_characters():
    assert z_search("a\0b\0b", "\0b") == [1, 3]


def test_search_agrees_with_kmp_on_random_inputs():
    rng = random.Random(11)
    for _ in range(300):
        text = "".join(rng.choice("abc") for _ in range(rng.randint(0, 40)))
        pattern = "".join(rng.choice("abc") for _ in range(rng.randint(0, 6)))
        assert z_search(text, pattern) == kmp_search(text, pattern)
