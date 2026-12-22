import random

import pytest

from structures.binary_lifting_lca import BinaryLiftingLCA

TREE = {1: [2, 3], 2: [4, 5], 3: [6], 5: [7, 8]}


def test_basic_queries():
    lca = BinaryLiftingLCA(TREE, 1)
    assert lca.lca(4, 5) == 2
    assert lca.lca(7, 4) == 2
    assert lca.lca(7, 6) == 1
    assert lca.lca(8, 5) == 5
    assert lca.lca(3, 3) == 3


def test_lca_is_symmetric():
    lca = BinaryLiftingLCA(TREE, 1)
    for u in TREE:
        for v in (4, 6, 8):
            assert lca.lca(u, v) == lca.lca(v, u)


def test_depth_and_distance():
    lca = BinaryLiftingLCA(TREE, 1)
    assert lca.depth(1) == 0
    assert lca.depth(8) == 3
    assert lca.distance(7, 8) == 2
    assert lca.distance(7, 6) == 5
    assert lca.distance(4, 4) == 0


def test_kth_ancestor():
    lca = BinaryLiftingLCA(TREE, 1)
    assert lca.kth_ancestor(8, 0) == 8
    assert lca.kth_ancestor(8, 1) == 5
    assert lca.kth_ancestor(8, 3) == 1
    assert lca.kth_ancestor(8, 100) == 1
    with pytest.raises(ValueError):
        lca.kth_ancestor(8, -1)


def test_single_vertex_tree():
    lca = BinaryLiftingLCA({"r": []}, "r")
    assert lca.lca("r", "r") == "r"
    assert lca.distance("r", "r") == 0


def test_root_can_be_any_vertex():
    lca = BinaryLiftingLCA(TREE, 5)
    assert lca.lca(4, 7) == 5
    assert lca.depth(2) == 1
    assert lca.lca(4, 6) == 2


def test_unknown_root_and_vertices():
    with pytest.raises(KeyError):
        BinaryLiftingLCA(TREE, 99)
    lca = BinaryLiftingLCA({1: [2], 10: [11]}, 1)
    assert 11 not in lca
    with pytest.raises(KeyError):
        lca.lca(1, 11)
    with pytest.raises(KeyError):
        lca.kth_ancestor(11, 1)


def test_deep_chain():
    n = 20000
    lca = BinaryLiftingLCA({i: [i + 1] for i in range(n)}, 0)
    assert lca.lca(n - 1, n // 2) == n // 2
    assert lca.kth_ancestor(n, 12345) == n - 12345


def test_matches_naive_on_random_trees():
    rng = random.Random(3)
    for _ in range(50):
        n = rng.randint(1, 40)
        parent = {i: rng.randrange(i) for i in range(1, n)}
        tree = {i: [] for i in range(n)}
        for child, par in parent.items():
            tree[par].append(child)
        lca = BinaryLiftingLCA(tree, 0)

        def ancestors(v):
            chain = [v]
            while v != 0:
                v = parent[v]
                chain.append(v)
            return chain

        for _ in range(30):
            u, v = rng.randrange(n), rng.randrange(n)
            au = ancestors(u)
            av = set(ancestors(v))
            expected = next(a for a in au if a in av)
            assert lca.lca(u, v) == expected
