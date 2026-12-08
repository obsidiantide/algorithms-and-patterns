"""Aho-Corasick multi-pattern matching automaton."""
from collections import deque
from typing import Dict, List, Sequence, Tuple


class AhoCorasick:
    """Automaton that finds all occurrences of many patterns in one pass.

    Time Complexity: O(total pattern length) to build,
        O(n + z) to search, where n is the text length and z the number of matches
    Space Complexity: O(total pattern length)
    """

    def __init__(self, patterns: Sequence[str]) -> None:
        self._next: List[Dict[str, int]] = [{}]
        self._fail: List[int] = [0]
        self._out: List[List[str]] = [[]]
        self._empty = False
        for p in dict.fromkeys(patterns):
            self._add(p)
        self._build()

    def _add(self, pattern: str) -> None:
        if pattern == "":
            self._empty = True
            return
        node = 0
        for ch in pattern:
            nxt = self._next[node].get(ch)
            if nxt is None:
                nxt = len(self._next)
                self._next.append({})
                self._fail.append(0)
                self._out.append([])
                self._next[node][ch] = nxt
            node = nxt
        self._out[node].append(pattern)

    def _build(self) -> None:
        queue = deque(self._next[0].values())
        while queue:
            node = queue.popleft()
            for ch, child in self._next[node].items():
                f = self._fail[node]
                while f and ch not in self._next[f]:
                    f = self._fail[f]
                self._fail[child] = self._next[f].get(ch, 0)
                self._out[child] = self._out[child] + self._out[self._fail[child]]
                queue.append(child)

    def search(self, text: str) -> List[Tuple[int, str]]:
        """Return ``(start_index, pattern)`` for every occurrence in ``text``.

        Results are ordered by end position; overlapping matches are included.
        An empty pattern matches at every position ``0..len(text)``.
        """
        found: List[Tuple[int, str]] = []
        if self._empty:
            found.append((0, ""))
        node = 0
        for i, ch in enumerate(text):
            while node and ch not in self._next[node]:
                node = self._fail[node]
            node = self._next[node].get(ch, 0)
            if self._empty:
                found.append((i + 1, ""))
            for p in self._out[node]:
                found.append((i - len(p) + 1, p))
        return found


def aho_corasick_search(text: str, patterns: Sequence[str]) -> Dict[str, List[int]]:
    """Map every distinct pattern to the sorted list of its start indices."""
    result: Dict[str, List[int]] = {p: [] for p in patterns}
    for start, p in AhoCorasick(patterns).search(text):
        result[p].append(start)
    for starts in result.values():
        starts.sort()
    return result
