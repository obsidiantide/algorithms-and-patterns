import itertools
import random

import pytest

from algorithms.graphs.max_flow import max_flow


def test_classic_clrs_network():
    capacity = {
        "s": {"v1": 16, "v2": 13},
        "v1": {"v3": 12},
        "v2": {"v1": 4, "v4": 14},
        "v3": {"v2": 9, "t": 20},
        "v4": {"v3": 7, "t": 4},
    }
    value, _ = max_flow(capacity, "s", "t")
    assert value == 23


def test_disconnected_sink_has_zero_flow():
    value, flow = max_flow({0: {1: 5}, 2: {3: 5}}, 0, 3)
    assert value == 0
    assert flow[0][1] == 0


def test_parallel_paths_add_up():
    capacity = {0: {1: 3, 2: 2}, 1: {3: 3}, 2: {3: 2}}
    assert max_flow(capacity, 0, 3)[0] == 5


def test_bottleneck_limits_flow():
    assert max_flow({0: {1: 100}, 1: {2: 1}, 2: {3: 100}}, 0, 3)[0] == 1


def test_antiparallel_edges():
    capacity = {0: {1: 4}, 1: {0: 3, 2: 4}}
    assert max_flow(capacity, 0, 2)[0] == 4


def test_invalid_input():
    with pytest.raises(ValueError):
        max_flow({0: {1: -1}}, 0, 1)
    with pytest.raises(ValueError):
        max_flow({0: {1: 1}}, 0, 9)
    with pytest.raises(ValueError):
        max_flow({0: {1: 1}}, 0, 0)


def _brute_min_cut(capacity, vertices, s, t):
    others = [v for v in vertices if v not in (s, t)]
    best = None
    for r in range(len(others) + 1):
        for subset in itertools.combinations(others, r):
            side = {s, *subset}
            cut = sum(
                c for u, row in capacity.items() for v, c in row.items()
                if u in side and v not in side
            )
            best = cut if best is None else min(best, cut)
    return best


def test_flow_is_valid_and_matches_min_cut_on_random_graphs():
    rng = random.Random(7)
    for _ in range(60):
        n = rng.randint(2, 6)
        capacity = {u: {} for u in range(n)}
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.4:
                    capacity[u][v] = rng.randint(0, 9)
        value, flow = max_flow(capacity, 0, n - 1)
        assert value == _brute_min_cut(capacity, range(n), 0, n - 1)
        for u, row in flow.items():
            for v, f in row.items():
                assert 0 <= f <= capacity[u][v]
        for v in range(1, n - 1):
            inflow = sum(row.get(v, 0) for row in flow.values())
            outflow = sum(flow[v].values())
            assert inflow == outflow
