# Roadmap

Backlog grouped by domain. Mark items `- [x]` when done.

## A. Core features (new algorithms and structures)
- [x] Knuth-Morris-Pratt substring search (`algorithms/strings/kmp.py`)
- [x] Segment tree with range-sum and point update
- [x] A* pathfinding on a grid
- [x] Sliding-window rate limiter in `utils/sliding_window.py`
- [x] Z-algorithm array and substring search (`algorithms/strings/z_algorithm.py`)
- [x] Rabin-Karp multi-pattern search (`algorithms/strings/rabin_karp.py`)
- [x] Manacher longest palindromic substring (`algorithms/strings/manacher.py`)
- [x] Aho-Corasick multi-pattern automaton (`algorithms/strings/aho_corasick.py`)
- [x] Prim minimum spanning tree (`algorithms/graphs/prim.py`)
- [x] Tarjan strongly connected components (`algorithms/graphs/scc.py`)
- [x] Longest increasing subsequence in O(n log n) (`algorithms/dynamic/lis.py`)
- [x] Bipartite check with two-colouring (`algorithms/graphs/bipartite.py`)
- [x] Sparse table for static range min/max/gcd queries (`structures/sparse_table.py`)
- [x] Bridges and articulation points (`algorithms/graphs/bridges.py`)
- [x] Binary lifting LCA for rooted trees (`structures/binary_lifting_lca.py`)
- [x] Edmonds-Karp maximum flow (`algorithms/graphs/max_flow.py`)
- [x] Hopcroft-Karp bipartite matching (`algorithms/graphs/matching.py`)
- [ ] Bitmask DP travelling salesman (`algorithms/dynamic/tsp.py`)
- [ ] Suffix array with LCP (`algorithms/strings/suffix_array.py`)

## B. Test coverage
- [x] Property-based comparison tests for sorting against `sorted()`
- [x] Concurrency tests for `CircuitBreaker` and `TokenBucketRateLimiter`

## C. Architecture and refactoring
- [x] Shared `Graph` type alias for unweighted graph algorithms (`algorithms/graphs/_types.py`)
- [x] Add `__init__.py` packages for algorithms, structures, utils and patterns
- [x] Share edge-list validation between Bellman-Ford and Floyd-Warshall

## D. Performance and polish
- [x] Add type-checking (mypy) config and fix reported issues
- [x] Benchmark script comparing sorting implementations (`python -m benchmarks.bench_sorting`)
- [x] CI workflow running pytest and mypy on Python 3.10-3.13
