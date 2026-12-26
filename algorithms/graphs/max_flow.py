"""Maximum flow via Edmonds-Karp (BFS augmenting paths)."""
from collections import deque
from typing import Dict, Hashable, Mapping, Tuple, TypeVar

T = TypeVar("T", bound=Hashable)


def max_flow(
    capacity: Mapping[T, Mapping[T, int]], source: T, sink: T
) -> Tuple[int, Dict[T, Dict[T, int]]]:
    """Return ``(value, flow)`` for the maximum ``source`` -> ``sink`` flow.

    ``capacity[u][v]`` is the capacity of the directed edge ``u -> v``.
    ``flow`` maps every edge of the input to the net flow routed over it
    (edges that carry no flow are reported as 0).

    Raises ``ValueError`` for negative capacities, unknown terminals or
    ``source == sink``.

    Time Complexity: O(V * E^2)
    Space Complexity: O(V + E)
    """
    vertices = set(capacity)
    for u, row in capacity.items():
        for v, cap in row.items():
            if cap < 0:
                raise ValueError(f"negative capacity on edge {u!r} -> {v!r}")
            vertices.add(v)
    if source not in vertices or sink not in vertices:
        raise ValueError("source and sink must be vertices of the graph")
    if source == sink:
        raise ValueError("source and sink must differ")

    residual: Dict[T, Dict[T, int]] = {v: {} for v in vertices}
    for u, row in capacity.items():
        for v, cap in row.items():
            residual[u][v] = cap
            residual[v].setdefault(u, 0)

    total = 0
    while True:
        parent: Dict[T, T] = {}
        seen = {source}
        queue = deque([source])
        while queue and sink not in seen:
            u = queue.popleft()
            for v, cap in residual[u].items():
                if cap > 0 and v not in seen:
                    seen.add(v)
                    parent[v] = u
                    queue.append(v)
        if sink not in seen:
            break

        bottleneck = None
        v = sink
        while v != source:
            cap = residual[parent[v]][v]
            bottleneck = cap if bottleneck is None else min(bottleneck, cap)
            v = parent[v]
        assert bottleneck is not None
        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= bottleneck
            residual[v][u] += bottleneck
            v = u
        total += bottleneck

    # residual[u][v] = capacity - net flow, so the net flow is the difference.
    flow: Dict[T, Dict[T, int]] = {
        u: {v: max(0, cap - residual[u][v]) for v, cap in row.items()}
        for u, row in capacity.items()
    }
    return total, flow
