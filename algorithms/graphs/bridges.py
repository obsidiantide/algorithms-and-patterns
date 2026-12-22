"""Bridges and articulation points of an undirected graph."""
from typing import Dict, Hashable, Iterator, List, Optional, Set, Tuple, TypeVar

from ._types import Graph

T = TypeVar("T", bound=Hashable)


def _undirected_adjacency(graph: Graph[T]) -> Dict[T, List[T]]:
    """Symmetrise ``graph``; self-loops are dropped, parallel edges kept."""
    adjacency: Dict[T, List[T]] = {}
    for u, neighbors in graph.items():
        adjacency.setdefault(u, [])
        for v in neighbors:
            adjacency.setdefault(v, [])
            if u == v:
                continue
            adjacency[u].append(v)
            adjacency[v].append(u)
    return adjacency


def _lowlink_scan(
    adjacency: Dict[T, List[T]],
) -> Tuple[List[Tuple[T, T]], Set[T]]:
    index: Dict[T, int] = {}
    low: Dict[T, int] = {}
    bridges: List[Tuple[T, T]] = []
    cut_vertices: Set[T] = set()
    counter = 0

    for root in adjacency:
        if root in index:
            continue
        index[root] = low[root] = counter
        counter += 1
        root_children = 0
        # Each frame: (node, parent, neighbour iterator, parent edge skipped?)
        work: List[Tuple[T, Optional[T], Iterator[T], List[bool]]] = [
            (root, None, iter(adjacency[root]), [False])
        ]
        while work:
            node, parent, neighbors, skipped = work[-1]
            advanced = False
            for nxt in neighbors:
                if nxt == parent and not skipped[0]:
                    # Skip exactly one edge back to the parent so that
                    # parallel edges still count as a cycle.
                    skipped[0] = True
                    continue
                if nxt in index:
                    low[node] = min(low[node], index[nxt])
                    continue
                index[nxt] = low[nxt] = counter
                counter += 1
                work.append((nxt, node, iter(adjacency[nxt]), [False]))
                advanced = True
                break
            if advanced:
                continue
            work.pop()
            if parent is None:
                continue
            low[parent] = min(low[parent], low[node])
            if low[node] > index[parent]:
                bridges.append((parent, node))
            if parent == root:
                root_children += 1
            elif low[node] >= index[parent]:
                cut_vertices.add(parent)
        if root_children > 1:
            cut_vertices.add(root)

    return bridges, cut_vertices


def find_bridges(graph: Graph[T]) -> List[Tuple[T, T]]:
    """Return the bridges of an undirected graph as ``(parent, child)`` pairs.

    A bridge is an edge whose removal increases the number of connected
    components. Edges are treated as undirected even when listed from one
    side only. Parallel edges are never bridges; self-loops are ignored.
    The search is iterative, so deep graphs do not hit the recursion limit.

    Time Complexity: O(V + E).
    Space Complexity: O(V + E).
    """
    return _lowlink_scan(_undirected_adjacency(graph))[0]


def find_articulation_points(graph: Graph[T]) -> Set[T]:
    """Return the articulation points (cut vertices) of an undirected graph.

    A vertex is an articulation point if removing it increases the number of
    connected components.

    Time Complexity: O(V + E).
    Space Complexity: O(V + E).
    """
    return _lowlink_scan(_undirected_adjacency(graph))[1]
