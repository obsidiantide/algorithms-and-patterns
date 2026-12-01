"""Rabin-Karp multi-pattern substring search using a rolling hash."""
from typing import Dict, List, Sequence

_BASE = 257
_MOD = (1 << 61) - 1


def _hash(s: str) -> int:
    h = 0
    for ch in s:
        h = (h * _BASE + ord(ch)) % _MOD
    return h


def rabin_karp_search(text: str, patterns: Sequence[str]) -> Dict[str, List[int]]:
    """Find all (possibly overlapping) occurrences of every pattern in ``text``.

    Returns a dict mapping each distinct pattern to the sorted list of start
    indices where it occurs. An empty pattern matches at every position
    ``0..len(text)``. Hash hits are verified by direct comparison, so hash
    collisions never produce false positives.

    Patterns are grouped by length; each distinct length needs one rolling-hash
    pass over the text.

    Time Complexity: O(k * n + total pattern length) expected, where k is the
        number of distinct pattern lengths
    Space Complexity: O(total pattern length)
    """
    result: Dict[str, List[int]] = {p: [] for p in patterns}
    n = len(text)

    by_length: Dict[int, Dict[int, List[str]]] = {}
    for p in result:
        if p == "":
            result[p] = list(range(n + 1))
        elif len(p) <= n:
            by_length.setdefault(len(p), {}).setdefault(_hash(p), []).append(p)

    for m, table in by_length.items():
        high = pow(_BASE, m - 1, _MOD)
        h = _hash(text[:m])
        for i in range(n - m + 1):
            candidates = table.get(h)
            if candidates:
                window = text[i:i + m]
                for p in candidates:
                    if p == window:
                        result[p].append(i)
            if i + m < n:
                h = ((h - ord(text[i]) * high) * _BASE + ord(text[i + m])) % _MOD
    return result
