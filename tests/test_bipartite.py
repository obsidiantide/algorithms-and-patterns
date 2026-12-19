import random

from algorithms.graphs.bipartite import bipartition, is_bipartite, two_color


def test_empty_graph_is_bipartite():
    assert is_bipartite({}) is True
    assert bipartition({}) == (set(), set())


def test_even_cycle_is_bipartite():
    graph = {0: [1], 1: [2], 2: [3], 3: [0]}
    left, right = bipartition(graph)
    assert {frozenset(left), frozenset(right)} == {frozenset({0, 2}), frozenset({1, 3})}


def test_odd_cycle_is_not_bipartite():
    graph = {0: [1], 1: [2], 2: [0]}
    assert is_bipartite(graph) is False
    assert two_color(graph) is None
    assert bipartition(graph) is None


def test_self_loop_is_not_bipartite():
    assert is_bipartite({"a": ["a"]}) is False


def test_one_directional_edges_are_treated_as_undirected():
    # 1 -> 0 is only listed from 1's side; triangle closes through it.
    graph = {0: [2], 1: [0, 2]}
    assert is_bipartite(graph) is False


def test_neighbour_only_vertices_are_coloured():
    color = two_color({"a": ["b"]})
    assert set(color) == {"a", "b"}
    assert color["a"] != color["b"]


def test_disconnected_components_are_all_checked():
    graph = {0: [1], 2: [3], 3: [4], 4: [2]}
    assert is_bipartite(graph) is False


def test_random_bipartite_graphs_are_accepted_and_coloured_properly():
    rng = random.Random(7)
    for _ in range(50):
        n_left, n_right = rng.randint(1, 8), rng.randint(1, 8)
        left = list(range(n_left))
        right = list(range(100, 100 + n_right))
        graph = {u: [v for v in right if rng.random() < 0.4] for u in left}
        color = two_color(graph)
        assert color is not None
        for u, neighbours in graph.items():
            for v in neighbours:
                assert color[u] != color[v]
