import random

from algorithms.graphs.matching import hopcroft_karp


def _check_valid(edges, matching):
    assert len(set(matching.values())) == len(matching)
    for u, v in matching.items():
        assert v in edges[u]


def test_empty():
    assert hopcroft_karp({}) == {}


def test_left_vertex_without_edges():
    assert hopcroft_karp({"a": [], "b": [1]}) == {"b": 1}


def test_perfect_matching_requires_augmenting_path():
    edges = {"a": [1, 2], "b": [1], "c": [2, 3]}
    matching = hopcroft_karp(edges)
    _check_valid(edges, matching)
    assert len(matching) == 3
    assert matching["b"] == 1


def test_more_left_than_right():
    edges = {i: [0] for i in range(4)}
    assert len(hopcroft_karp(edges)) == 1


def test_same_labels_on_both_sides_are_independent():
    edges = {1: [1], 2: [1, 2]}
    assert len(hopcroft_karp(edges)) == 2


def test_long_chain_does_not_overflow_recursion():
    n = 3000
    edges = {i: [i, i + 1] for i in range(n)}
    edges[0] = [0]
    matching = hopcroft_karp(edges)
    _check_valid(edges, matching)
    assert len(matching) == n


def _brute_force_size(edges):
    lefts = list(edges)

    def go(i, used):
        if i == len(lefts):
            return 0
        best = go(i + 1, used)
        for v in edges[lefts[i]]:
            if v not in used:
                best = max(best, 1 + go(i + 1, used | {v}))
        return best

    return go(0, frozenset())


def test_matches_brute_force_on_random_graphs():
    rng = random.Random(11)
    for _ in range(150):
        nl, nr = rng.randint(0, 6), rng.randint(1, 6)
        edges = {
            u: [v for v in range(nr) if rng.random() < 0.4] for u in range(nl)
        }
        matching = hopcroft_karp(edges)
        _check_valid(edges, matching)
        assert len(matching) == _brute_force_size(edges)
