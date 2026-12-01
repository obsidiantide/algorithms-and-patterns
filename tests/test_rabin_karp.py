"""Unit tests for Rabin-Karp multi-pattern search."""
import random

from algorithms.strings.kmp import kmp_search
from algorithms.strings.rabin_karp import rabin_karp_search


def test_basic_multi_pattern():
    res = rabin_karp_search("abracadabra", ["abra", "cad", "xyz"])
    assert res == {"abra": [0, 7], "cad": [4], "xyz": []}


def test_overlapping_matches():
    assert rabin_karp_search("aaaa", ["aa"]) == {"aa": [0, 1, 2]}


def test_empty_pattern_matches_everywhere():
    assert rabin_karp_search("abc", [""]) == {"": [0, 1, 2, 3]}


def test_empty_text():
    assert rabin_karp_search("", ["a", ""]) == {"a": [], "": [0]}


def test_pattern_longer_than_text():
    assert rabin_karp_search("ab", ["abc"]) == {"abc": []}


def test_no_patterns():
    assert rabin_karp_search("abc", []) == {}


def test_duplicate_patterns_collapse():
    assert rabin_karp_search("abab", ["ab", "ab"]) == {"ab": [0, 2]}


def test_patterns_of_different_lengths_and_prefixes():
    res = rabin_karp_search("banana", ["an", "ana", "banana", "a"])
    assert res["an"] == [1, 3]
    assert res["ana"] == [1, 3]
    assert res["banana"] == [0]
    assert res["a"] == [1, 3, 5]


def test_unicode():
    assert rabin_karp_search("привет мир, привет", ["привет", "мир"]) == {
        "привет": [0, 12],
        "мир": [7],
    }


def test_hash_collision_does_not_cause_false_positive(monkeypatch):
    import algorithms.strings.rabin_karp as rk

    monkeypatch.setattr(rk, "_hash", lambda s: 0)
    # Rolling update would diverge from the patched hash, so only the first
    # window can collide; verification must still reject it.
    assert rk.rabin_karp_search("abcd", ["xy"]) == {"xy": []}


def test_matches_kmp_on_random_inputs():
    rng = random.Random(7)
    for _ in range(200):
        text = "".join(rng.choice("ab") for _ in range(rng.randint(0, 30)))
        patterns = ["".join(rng.choice("ab") for _ in range(rng.randint(1, 4))) for _ in range(4)]
        res = rabin_karp_search(text, patterns)
        for p in set(patterns):
            assert res[p] == kmp_search(text, p)
