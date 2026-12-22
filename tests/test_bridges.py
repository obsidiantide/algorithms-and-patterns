import random

from algorithms.graphs.bridges import find_articulation_points, find_bridges


def _norm(edges):
    return {frozenset(e) for e in edges}


def _components(adjacency, removed_vertex=None, removed_edge=None):
    seen = set()
    count = 0
    for start in adjacency:
        if start == removed_vertex or start in seen:
            continue
        count += 1
        stack = [start]
        seen.add(start)
        while stack:
            u = stack.pop()
            for v in adjacency[u]:
                if v == removed_vertex or v in seen:
                    continue
                if removed_edge and frozenset((u, v)) == removed_edge:
                    continue
                seen.add(v)
                stack.append(v)
    return count


def test_empty_graph():
    assert find_bridges({}) == []
    assert find_articulation_points({}) == set()


def test_path_every_edge_is_a_bridge():
    graph = {0: [1], 1: [2], 2: [3]}
    assert _norm(find_bridges(graph)) == {
        frozenset({0, 1}), frozenset({1, 2}), frozenset({2, 3})
    }
    assert find_articulation_points(graph) == {1, 2}


def test_cycle_has_no_bridges_or_cut_vertices():
    graph = {0: [1], 1: [2], 2: [0]}
    assert find_bridges(graph) == []
    assert find_articulation_points(graph) == set()


def test_two_triangles_joined_by_a_bridge():
    graph = {0: [1, 2], 1: [2], 2: [3], 3: [4, 5], 4: [5]}
    assert _norm(find_bridges(graph)) == {frozenset({2, 3})}
    assert find_articulation_points(graph) == {2, 3}


def test_star_centre_is_the_only_cut_vertex():
    graph = {"c": ["a", "b", "d"]}
    assert find_articulation_points(graph) == {"c"}
    assert len(find_bridges(graph)) == 3


def test_parallel_edges_are_not_bridges():
    graph = {0: [1, 1], 1: [2]}
    assert _norm(find_bridges(graph)) == {frozenset({1, 2})}


def test_self_loops_are_ignored():
    graph = {0: [0, 1]}
    assert _norm(find_bridges(graph)) == {frozenset({0, 1})}
    assert find_articulation_points(graph) == set()


def test_disconnected_components():
    graph = {0: [1], 2: [3], 3: [4], 4: [2], 5: []}
    assert _norm(find_bridges(graph)) == {frozenset({0, 1})}
    assert find_articulation_points(graph) == set()


def test_deep_path_does_not_hit_recursion_limit():
    n = 5000
    graph = {i: [i + 1] for i in range(n)}
    assert len(find_bridges(graph)) == n
    assert find_articulation_points(graph) == set(range(1, n))


def test_matches_brute_force_on_random_graphs():
    rng = random.Random(7)
    for _ in range(150):
        n = rng.randint(1, 9)
        graph = {i: [] for i in range(n)}
        for _ in range(rng.randint(0, 12)):
            u, v = rng.randrange(n), rng.randrange(n)
            graph[u].append(v)
        adjacency = {i: set() for i in range(n)}
        for u, vs in graph.items():
            for v in vs:
                if u != v:
                    adjacency[u].add(v)
                    adjacency[v].add(u)
        base = _components(adjacency)
        expected_bridges = {
            frozenset((u, v))
            for u in adjacency
            for v in adjacency[u]
            if u < v and _components(adjacency, removed_edge=frozenset((u, v))) > base
        }
        # Parallel edges: treat multiplicity via the original lists.
        multi = {}
        for u, vs in graph.items():
            for v in vs:
                if u != v:
                    key = frozenset((u, v))
                    multi[key] = multi.get(key, 0) + 1
        expected_bridges = {e for e in expected_bridges if multi[e] == 1}
        expected_cuts = {
            v
            for v in adjacency
            if _components(adjacency, removed_vertex=v) > base - (0 if adjacency[v] else 1)
        }
        assert _norm(find_bridges(graph)) == expected_bridges
        assert find_articulation_points(graph) == expected_cuts
