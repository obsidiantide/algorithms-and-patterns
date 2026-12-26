"""Maximum bipartite matching via Hopcroft-Karp."""
from collections import deque
from typing import Dict, Hashable, Iterable, List, Mapping, Optional, TypeVar

L = TypeVar("L", bound=Hashable)
R = TypeVar("R", bound=Hashable)


def hopcroft_karp(edges: Mapping[L, Iterable[R]]) -> Dict[L, R]:
    """Return a maximum matching as a ``left -> right`` mapping.

    ``edges`` maps each left vertex to the right vertices it may be paired
    with. Left and right vertex sets are independent, so the same label may
    appear on both sides.

    Time Complexity: O(E * sqrt(V))
    Space Complexity: O(V + E)
    """
    adjacency: Dict[L, List[R]] = {u: list(vs) for u, vs in edges.items()}
    match_left: Dict[L, Optional[R]] = {u: None for u in adjacency}
    match_right: Dict[R, L] = {}
    dist: Dict[L, int] = {}

    def bfs() -> bool:
        queue: deque = deque()
        for u in adjacency:
            if match_left[u] is None:
                dist[u] = 0
                queue.append(u)
            else:
                dist[u] = -1
        found = False
        while queue:
            u = queue.popleft()
            for v in adjacency[u]:
                w = match_right.get(v)
                if w is None:
                    found = True
                elif dist[w] == -1:
                    dist[w] = dist[u] + 1
                    queue.append(w)
        return found

    def dfs(root: L) -> bool:
        # Iterative DFS so long augmenting paths cannot hit the recursion limit.
        stack = [(root, iter(adjacency[root]))]
        path: List[R] = []
        while stack:
            u, it = stack[-1]
            advanced = False
            for v in it:
                w = match_right.get(v)
                if w is None:
                    path.append(v)
                    for (lu, _), rv in zip(stack, path):
                        match_left[lu] = rv
                        match_right[rv] = lu
                    return True
                if dist[w] == dist[u] + 1:
                    path.append(v)
                    stack.append((w, iter(adjacency[w])))
                    advanced = True
                    break
            if not advanced:
                dist[u] = -1
                stack.pop()
                if path:
                    path.pop()
        return False

    while bfs():
        for u in adjacency:
            if match_left[u] is None:
                dfs(u)

    return {u: v for u, v in match_left.items() if v is not None}
