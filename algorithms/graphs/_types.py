"""Shared type aliases for graph algorithms."""
from typing import Iterable, Mapping, TypeVar

T = TypeVar("T")

#: Unweighted adjacency mapping: vertex -> iterable of neighbouring vertices.
Graph = Mapping[T, Iterable[T]]
