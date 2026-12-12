"""Unit tests for Tarjan's strongly connected components."""
from algorithms.graphs.scc import strongly_connected_components


def as_sets(components):
    return {frozenset(c) for c in components}


def test_empty_graph():
    assert strongly_connected_components({}) == []


def test_single_vertex_and_self_loop():
    assert strongly_connected_components({"A": []}) == [["A"]]
    assert strongly_connected_components({"A": ["A"]}) == [["A"]]


def test_dag_has_singleton_components():
    graph = {1: [2], 2: [3], 3: []}
    comps = strongly_connected_components(graph)
    assert as_sets(comps) == {frozenset([1]), frozenset([2]), frozenset([3])}


def test_reverse_topological_order():
    comps = strongly_connected_components({1: [2], 2: [3], 3: []})
    assert comps == [[3], [2], [1]]


def test_cycle_is_one_component():
    graph = {1: [2], 2: [3], 3: [1]}
    assert as_sets(strongly_connected_components(graph)) == {frozenset([1, 2, 3])}


def test_classic_example():
    graph = {
        1: [2], 2: [3, 5, 6], 3: [4, 7], 4: [3, 8],
        5: [1, 6], 6: [7], 7: [6], 8: [4, 7],
    }
    assert as_sets(strongly_connected_components(graph)) == {
        frozenset([1, 2, 5]),
        frozenset([3, 4, 8]),
        frozenset([6, 7]),
    }


def test_target_only_vertices_are_included():
    comps = strongly_connected_components({"A": ["B"]})
    assert as_sets(comps) == {frozenset("A"), frozenset("B")}


def test_deep_chain_does_not_overflow_recursion():
    n = 5000
    graph = {i: [i + 1] for i in range(n)}
    graph[n] = [0]
    comps = strongly_connected_components(graph)
    assert len(comps) == 1 and len(comps[0]) == n + 1
