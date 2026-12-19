"""Sparse table for static idempotent range queries (min, max, gcd, ...)."""
from math import gcd
from typing import Callable, Generic, List, Sequence, TypeVar

T = TypeVar("T")


class SparseTable(Generic[T]):
    """Immutable range-query structure for an *idempotent* operation.

    The operation must satisfy ``op(x, x) == x`` and be associative and
    commutative (``min``, ``max``, ``gcd``, bitwise and/or), since overlapping
    blocks are combined at query time.

    Time Complexity:
        build: O(n log n)
        query: O(1)
    Space Complexity: O(n log n)
    """

    def __init__(self, values: Sequence[T], op: Callable[[T, T], T] = min) -> None:  # type: ignore[assignment]
        self._op = op
        self._n = len(values)
        self._table: List[List[T]] = [list(values)]
        j = 1
        while (1 << j) <= self._n:
            prev = self._table[j - 1]
            half = 1 << (j - 1)
            self._table.append(
                [op(prev[i], prev[i + half]) for i in range(self._n - (1 << j) + 1)]
            )
            j += 1

    def __len__(self) -> int:
        return self._n

    def query(self, left: int, right: int) -> T:
        """Return ``op`` over the inclusive index range ``[left, right]``."""
        if not 0 <= left <= right < self._n:
            raise IndexError(f"invalid range [{left}, {right}] for size {self._n}")
        j = (right - left + 1).bit_length() - 1
        row = self._table[j]
        return self._op(row[left], row[right - (1 << j) + 1])


def range_gcd_table(values: Sequence[int]) -> "SparseTable[int]":
    """Convenience constructor for range-gcd queries."""
    return SparseTable(values, gcd)
