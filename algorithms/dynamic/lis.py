"""Longest increasing subsequence (strict) in O(n log n)."""
from bisect import bisect_left
from typing import Any, List, Sequence, TypeVar

T = TypeVar("T")


def lis_length(arr: Sequence[T]) -> int:
    """Return the length of the longest strictly increasing subsequence.

    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    tails: List[Any] = []
    for x in arr:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


def longest_increasing_subsequence(arr: Sequence[T]) -> List[T]:
    """Return one longest strictly increasing subsequence of ``arr``.

    Among several answers the one ending at the earliest-found minimal tail is
    returned; an empty input yields an empty list.

    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    tails: List[Any] = []
    tail_idx: List[int] = []  # index in arr of each tail
    prev: List[int] = [-1] * len(arr)

    for j, x in enumerate(arr):
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
            tail_idx.append(j)
        else:
            tails[i] = x
            tail_idx[i] = j
        prev[j] = tail_idx[i - 1] if i > 0 else -1

    result: List[T] = []
    k = tail_idx[-1] if tail_idx else -1
    while k != -1:
        result.append(arr[k])
        k = prev[k]
    result.reverse()
    return result
