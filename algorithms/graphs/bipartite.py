"""Bipartite graph check via BFS two-colouring."""
from collections import deque
from typing import Dict, List, Optional, Set, Tuple

from algorithms.graphs._types import Graph, T


def two_color(graph: Graph[T]) -> Optional[Dict[T, int]]:
    """Return a 0/1 colouring of an undirected graph, or ``None`` if impossible.

    Edges are treated as undirected: an edge listed only in one direction is
    still honoured. Vertices that only appear as neighbours are included.
    Self-loops make a graph non-bipartite.

    Time Complexity: O(V + E)
    Space Complexity: O(V + E)
    """
    adjacency: Dict[T, List[T]] = {}
    for u, neighbours in graph.items():
        adjacency.setdefault(u, [])
        for v in neighbours:
            adjacency[u].append(v)
            adjacency.setdefault(v, []).append(u)

    color: Dict[T, int] = {}
    for start in adjacency:
        if start in color:
            continue
        color[start] = 0
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in adjacency[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    queue.append(v)
                elif color[v] == color[u]:
                    return None
    return color


def is_bipartite(graph: Graph[T]) -> bool:
    """Return ``True`` if the undirected graph can be two-coloured."""
    return two_color(graph) is not None


def bipartition(graph: Graph[T]) -> Optional[Tuple[Set[T], Set[T]]]:
    """Return the two vertex sets of a bipartite graph, or ``None``."""
    color = two_color(graph)
    if color is None:
        return None
    left = {v for v, c in color.items() if c == 0}
    right = {v for v, c in color.items() if c == 1}
    return left, right
