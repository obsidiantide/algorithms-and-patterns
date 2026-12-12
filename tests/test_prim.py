"""Unit tests for Prim's algorithm."""
import random

import pytest
from algorithms.graphs.kruskal import kruskal
from algorithms.graphs.prim import prim


def test_empty_graph():
    assert prim({}) == (0.0, [])


def test_single_vertex():
    assert prim({"A": {}}) == (0.0, [])


def test_triangle_picks_two_lightest_edges():
    graph = {"A": {"B": 1, "C": 3}, "B": {"C": 2}}
    weight, mst = prim(graph)
    assert weight == 3.0
    assert len(mst) == 2
    assert {frozenset((u, v)) for u, v, _ in mst} == {
        frozenset("AB"),
        frozenset("BC"),
    }


def test_edge_listed_on_one_side_is_undirected():
    weight, mst = prim({"A": {"B": 4}})
    assert weight == 4.0
    assert mst == [("A", "B", 4.0)]


def test_disconnected_graph_gives_forest():
    graph = {"A": {"B": 1}, "C": {"D": 5}}
    weight, mst = prim(graph)
    assert weight == 6.0
    assert len(mst) == 2


def test_self_loops_are_ignored():
    weight, mst = prim({"A": {"A": 1, "B": 2}})
    assert weight == 2.0
    assert mst == [("A", "B", 2.0)]


def test_unorderable_vertices_with_equal_weights():
    graph = {1: {"x": 1.0, (2, 3): 1.0}, "x": {(2, 3): 1.0}}
    weight, mst = prim(graph)
    assert weight == 2.0
    assert len(mst) == 2


def test_negative_weights():
    weight, _ = prim({"A": {"B": -2, "C": 1}, "B": {"C": -1}})
    assert weight == -3.0


def test_nan_weight_rejected():
    with pytest.raises(ValueError):
        prim({"A": {"B": float("nan")}})


@pytest.mark.parametrize("seed", range(20))
def test_total_weight_matches_kruskal(seed):
    rng = random.Random(seed)
    n = rng.randint(2, 12)
    graph = {i: {} for i in range(n)}
    for _ in range(rng.randint(0, 30)):
        u, v = rng.randrange(n), rng.randrange(n)
        if u != v and u not in graph[v] and v not in graph[u]:
            graph[u][v] = rng.randint(1, 20)
    p_weight, p_edges = prim(graph)
    k_weight, k_edges = kruskal(graph)
    assert p_weight == pytest.approx(k_weight)
    assert len(p_edges) == len(k_edges)
