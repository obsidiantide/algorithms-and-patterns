"""Lowest common ancestor via binary lifting on a rooted tree."""
from typing import Dict, Generic, Hashable, Iterable, List, Mapping, TypeVar

T = TypeVar("T", bound=Hashable)


class BinaryLiftingLCA(Generic[T]):
    """Answer LCA, k-th ancestor and distance queries on a rooted tree.

    The tree is given as an undirected adjacency mapping ``{u: neighbours}``
    (edges may be listed from one side only). Only the component containing
    ``root`` is indexed; queries on other vertices raise ``KeyError``.
    Preprocessing is iterative, so deep trees do not hit the recursion limit.

    Time Complexity:
        build: O(n log n)
        lca / kth_ancestor / distance: O(log n)
    Space Complexity: O(n log n)
    """

    def __init__(self, tree: Mapping[T, Iterable[T]], root: T) -> None:
        adjacency: Dict[T, List[T]] = {}
        for u, neighbors in tree.items():
            adjacency.setdefault(u, [])
            for v in neighbors:
                adjacency.setdefault(v, [])
                adjacency[u].append(v)
                adjacency[v].append(u)
        if root not in adjacency:
            raise KeyError(root)

        self._root = root
        self._depth: Dict[T, int] = {root: 0}
        parent: Dict[T, T] = {root: root}
        order = [root]
        for u in order:  # BFS; appending while iterating is intentional.
            for v in adjacency[u]:
                if v not in self._depth:
                    self._depth[v] = self._depth[u] + 1
                    parent[v] = u
                    order.append(v)

        levels = max(1, max(self._depth.values()).bit_length())
        self._up: List[Dict[T, T]] = [parent]
        for j in range(1, levels):
            prev = self._up[j - 1]
            self._up.append({v: prev[prev[v]] for v in order})

    def __contains__(self, vertex: object) -> bool:
        return vertex in self._depth

    def depth(self, vertex: T) -> int:
        """Return the number of edges between ``vertex`` and the root."""
        return self._depth[vertex]

    def kth_ancestor(self, vertex: T, k: int) -> T:
        """Return the ``k``-th ancestor, clamped to the root if ``k`` is too big."""
        if k < 0:
            raise ValueError("k must be non-negative")
        if vertex not in self._depth:
            raise KeyError(vertex)
        if k >= self._depth[vertex]:
            return self._root
        j = 0
        while k:
            if k & 1:
                vertex = self._up[j][vertex]
            k >>= 1
            j += 1
        return vertex

    def lca(self, u: T, v: T) -> T:
        """Return the lowest common ancestor of ``u`` and ``v``."""
        du, dv = self._depth[u], self._depth[v]
        if du > dv:
            u, v, du, dv = v, u, dv, du
        v = self.kth_ancestor(v, dv - du)
        if u == v:
            return u
        for table in reversed(self._up):
            if table[u] != table[v]:
                u, v = table[u], table[v]
        return self._up[0][u]

    def distance(self, u: T, v: T) -> int:
        """Return the number of edges on the path between ``u`` and ``v``."""
        return self._depth[u] + self._depth[v] - 2 * self._depth[self.lca(u, v)]
