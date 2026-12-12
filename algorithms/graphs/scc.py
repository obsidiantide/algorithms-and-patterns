"""Tarjan's algorithm for strongly connected components."""
from typing import Dict, Hashable, List, Set, TypeVar

from ._types import Graph

T = TypeVar("T", bound=Hashable)


def strongly_connected_components(graph: Graph[T]) -> List[List[T]]:
    """Return the strongly connected components of a directed graph.

    Components are produced in reverse topological order of the condensation
    graph: a component appears before every component that can reach it.
    The implementation is iterative, so deep graphs do not hit the recursion
    limit.

    Args:
        graph: Adjacency mapping ``{u: neighbours}``. Vertices that only
            appear as targets are included.

    Time Complexity: O(V + E).
    Space Complexity: O(V).
    """
    adjacency: Dict[T, List[T]] = {}
    for u, neighbors in graph.items():
        adjacency.setdefault(u, [])
        for v in neighbors:
            adjacency[u].append(v)
            adjacency.setdefault(v, [])

    index: Dict[T, int] = {}
    low: Dict[T, int] = {}
    on_stack: Set[T] = set()
    stack: List[T] = []
    components: List[List[T]] = []
    counter = 0

    for root in adjacency:
        if root in index:
            continue
        index[root] = low[root] = counter
        counter += 1
        stack.append(root)
        on_stack.add(root)
        work = [(root, iter(adjacency[root]))]
        while work:
            node, neighbors = work[-1]
            advanced = False
            for nxt in neighbors:
                if nxt not in index:
                    index[nxt] = low[nxt] = counter
                    counter += 1
                    stack.append(nxt)
                    on_stack.add(nxt)
                    work.append((nxt, iter(adjacency[nxt])))
                    advanced = True
                    break
                if nxt in on_stack:
                    low[node] = min(low[node], index[nxt])
            if advanced:
                continue
            work.pop()
            if work:
                parent = work[-1][0]
                low[parent] = min(low[parent], low[node])
            if low[node] == index[node]:
                component: List[T] = []
                while True:
                    member = stack.pop()
                    on_stack.discard(member)
                    component.append(member)
                    if member == node:
                        break
                components.append(component)

    return components
