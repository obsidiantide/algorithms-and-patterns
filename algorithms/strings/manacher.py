"""Manacher's algorithm: longest palindromic substring in linear time."""
from typing import List


def palindrome_radii(s: str) -> List[int]:
    """Return the palindrome radii over the ``#``-interleaved form of ``s``.

    The result has ``2 * len(s) + 1`` entries. Entry ``i`` is the length of the
    longest palindrome of ``s`` centred at that position (a character for odd
    ``i``, a gap between characters for even ``i``). Interleaving is done by
    index arithmetic, so any input characters (including ``#``) are supported.

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    n = len(s)
    size = 2 * n + 1
    radii = [0] * size
    centre = right = 0  # rightmost palindrome found so far: [centre - r, centre + r]

    def char_at(pos: int) -> str:
        # Odd positions hold characters of ``s``; even positions are separators.
        return s[(pos - 1) // 2] if pos % 2 == 1 else ""

    for i in range(size):
        if i < right:
            radii[i] = min(right - i, radii[2 * centre - i])
        while True:
            lo, hi = i - radii[i] - 1, i + radii[i] + 1
            if lo < 0 or hi >= size:
                break
            # Separators always match; real characters must be equal.
            if lo % 2 == 1 and char_at(lo) != char_at(hi):
                break
            radii[i] += 1
        if i + radii[i] > right:
            centre, right = i, i + radii[i]
    return radii


def longest_palindrome(s: str) -> str:
    """Return the leftmost longest palindromic substring of ``s``.

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if not s:
        return ""
    radii = palindrome_radii(s)
    best_centre = max(range(len(radii)), key=lambda i: (radii[i], -i))
    start = (best_centre - radii[best_centre]) // 2
    return s[start:start + radii[best_centre]]


def count_palindromic_substrings(s: str) -> int:
    """Count palindromic substrings (by position, so equal ones are counted separately).

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    return sum((r + 1) // 2 for r in palindrome_radii(s))
