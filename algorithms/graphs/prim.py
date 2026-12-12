"""Prim's algorithm for computing Minimum Spanning Trees (MST)."""
import heapq
from itertools import count
from typing import Hashable, List, Mapping, Set, Tuple, TypeVar

T = TypeVar("T", bound=Hashable)


def prim(
    graph: Mapping[T, Mapping[T, float]],
) -> Tuple[float, List[Tuple[T, T, float]]]:
    """Compute the Minimum Spanning Forest of an undirected weighted graph.

    The graph is treated as undirected: an edge listed under either endpoint
    is usable in both directions. A tree is grown from every not yet visited
    vertex, so disconnected graphs yield a spanning forest.

    Args:
        graph: Adjacency mapping ``{u: {v: weight}}``.

    Returns:
        ``(total_weight, mst_edges)`` where each edge is ``(parent, child,
        weight)`` in the order it was added to the tree.

    Raises:
        ValueError: If an edge weight is NaN.

    Time Complexity: O(E log V) using a binary heap.
    Space Complexity: O(V + E).
    """
    adjacency: dict = {}
    for u, neighbors in graph.items():
        adjacency.setdefault(u, [])
        for v, weight in neighbors.items():
            w = float(weight)
            if w != w:
                raise ValueError(f"edge weight {u!r} -> {v!r} is NaN")
            adjacency.setdefault(v, [])
            if u == v:
                continue
            adjacency[u].append((v, w))
            adjacency[v].append((u, w))

    visited: Set[T] = set()
    mst_edges: List[Tuple[T, T, float]] = []
    total_weight = 0.0
    tie = count()  # keeps heap entries comparable for unorderable vertices

    for root in adjacency:
        if root in visited:
            continue
        visited.add(root)
        heap: list = [
            (w, next(tie), root, v) for v, w in adjacency[root]
        ]
        heapq.heapify(heap)
        while heap:
            w, _, u, v = heapq.heappop(heap)
            if v in visited:
                continue
            visited.add(v)
            mst_edges.append((u, v, w))
            total_weight += w
            for nxt, nw in adjacency[v]:
                if nxt not in visited:
                    heapq.heappush(heap, (nw, next(tie), v, nxt))

    return total_weight, mst_edges
