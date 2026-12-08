"""Unit tests for the Aho-Corasick automaton."""
import random

from algorithms.strings.aho_corasick import AhoCorasick, aho_corasick_search
from algorithms.strings.rabin_karp import rabin_karp_search


def test_classic_example():
    res = aho_corasick_search("ushers", ["he", "she", "his", "hers"])
    assert res == {"he": [2], "she": [1], "his": [], "hers": [2]}


def test_overlapping_matches():
    assert aho_corasick_search("aaaa", ["aa", "a"]) == {"aa": [0, 1, 2], "a": [0, 1, 2, 3]}


def test_pattern_that_is_suffix_of_another():
    res = aho_corasick_search("xabcx", ["abc", "bc", "c"])
    assert res == {"abc": [1], "bc": [2], "c": [3]}


def test_empty_pattern_matches_everywhere():
    assert aho_corasick_search("abc", [""]) == {"": [0, 1, 2, 3]}


def test_empty_text_and_no_patterns():
    assert aho_corasick_search("", ["a", ""]) == {"a": [], "": [0]}
    assert aho_corasick_search("abc", []) == {}


def test_duplicate_patterns_are_reported_once():
    assert aho_corasick_search("abab", ["ab", "ab"]) == {"ab": [0, 2]}


def test_search_returns_start_and_pattern_in_end_order():
    ac = AhoCorasick(["he", "she"])
    assert ac.search("she") == [(0, "she"), (1, "he")]


def test_matches_rabin_karp_on_random_inputs():
    rng = random.Random(7)
    for _ in range(200):
        text = "".join(rng.choice("abc") for _ in range(rng.randint(0, 30)))
        patterns = ["".join(rng.choice("abc") for _ in range(rng.randint(0, 4)))
                    for _ in range(rng.randint(0, 6))]
        assert aho_corasick_search(text, patterns) == rabin_karp_search(text, patterns)
