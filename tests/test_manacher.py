"""Unit tests for Manacher's algorithm."""
import random

from algorithms.strings.manacher import (
    count_palindromic_substrings,
    longest_palindrome,
    palindrome_radii,
)


def naive_longest(s: str) -> str:
    best = ""
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            sub = s[i:j]
            if sub == sub[::-1] and len(sub) > len(best):
                best = sub
    return best


def naive_count(s: str) -> int:
    return sum(
        s[i:j] == s[i:j][::-1] for i in range(len(s)) for j in range(i + 1, len(s) + 1)
    )


def test_empty_and_single():
    assert longest_palindrome("") == ""
    assert longest_palindrome("x") == "x"
    assert palindrome_radii("") == [0]
    assert count_palindromic_substrings("") == 0


def test_known_cases():
    assert longest_palindrome("babad") == "bab"  # leftmost wins over "aba"
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("forgeeksskeegfor") == "geeksskeeg"
    assert longest_palindrome("abc") == "a"
    assert longest_palindrome("aaaa") == "aaaa"


def test_hash_characters_are_plain_input():
    assert longest_palindrome("a#b#a") == "a#b#a"
    assert longest_palindrome("##") == "##"
    assert longest_palindrome("a#b") == "a"


def test_count():
    assert count_palindromic_substrings("abc") == 3
    assert count_palindromic_substrings("aaa") == 6
    assert count_palindromic_substrings("abba") == 6


def test_radii_shape():
    assert palindrome_radii("aba") == [0, 1, 0, 3, 0, 1, 0]


def test_matches_naive_on_random_strings():
    rng = random.Random(7)
    for _ in range(300):
        s = "".join(rng.choice("ab#") for _ in range(rng.randint(0, 14)))
        assert longest_palindrome(s) == naive_longest(s)
        assert count_palindromic_substrings(s) == naive_count(s)
