"""Z-algorithm: linear-time prefix matching and substring search."""
from typing import List


def z_array(s: str) -> List[int]:
    """Compute the Z-array of ``s``.

    ``z[i]`` is the length of the longest substring starting at ``i`` that is
    also a prefix of ``s``. By convention ``z[0] == len(s)``.

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    n = len(s)
    z = [0] * n
    if n == 0:
        return z
    z[0] = n
    left = right = 0
    for i in range(1, n):
        if i < right:
            z[i] = min(right - i, z[i - left])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > right:
            left, right = i, i + z[i]
    return z


def z_search(text: str, pattern: str) -> List[int]:
    """Return the start indices of all (possibly overlapping) occurrences.

    An empty pattern matches at every position ``0..len(text)``. No sentinel
    character is used, so any input string is supported.

    Time Complexity: O(n + m)
    Space Complexity: O(n + m)
    """
    if not pattern:
        return list(range(len(text) + 1))
    m = len(pattern)
    pz = z_array(pattern)
    n = len(text)
    matches: List[int] = []
    left = right = 0  # rightmost window text[left:right] matching a pattern prefix
    for i in range(n):
        k = 0
        if i < right:
            k = min(right - i, pz[i - left])
        while k < m and i + k < n and text[i + k] == pattern[k]:
            k += 1
        if k == m:
            matches.append(i)
        if i + k > right:
            left, right = i, i + k
    return matches
