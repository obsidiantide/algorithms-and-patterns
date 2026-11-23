"""Benchmark the sorting implementations against the built-in ``sorted``.

Run from the repository root::

    python -m benchmarks.bench_sorting
    python -m benchmarks.bench_sorting --sizes 1000 5000 --repeat 5
"""
import argparse
import random
import time
from typing import Callable, Dict, List, Sequence

from algorithms.sorting.heap_sort import heap_sort
from algorithms.sorting.merge_sort import merge_sort
from algorithms.sorting.quick_sort import quick_sort

Sorter = Callable[[List[int]], Sequence[int]]

SORTERS: Dict[str, Sorter] = {
    "heap_sort": heap_sort,
    "merge_sort": merge_sort,
    "quick_sort": quick_sort,
    "sorted": sorted,
}


def make_inputs(size: int, seed: int = 0) -> Dict[str, List[int]]:
    """Builds the input shapes every sorter is measured on."""
    rng = random.Random(seed)
    data = [rng.randint(0, size) for _ in range(size)]
    return {
        "random": data,
        "sorted": sorted(data),
        "reversed": sorted(data, reverse=True),
        "few_unique": [rng.randint(0, 5) for _ in range(size)],
    }


def best_time(sorter: Sorter, data: List[int], repeat: int) -> float:
    """Returns the best wall-clock time in seconds over ``repeat`` runs."""
    best = float("inf")
    for _ in range(repeat):
        copy = list(data)  # sorters may sort in place
        start = time.perf_counter()
        sorter(copy)
        best = min(best, time.perf_counter() - start)
    return best


def run(sizes: Sequence[int], repeat: int) -> List[str]:
    """Runs all benchmarks and returns the formatted report lines."""
    lines = [f"{'size':>8} {'input':<11}" + "".join(f"{name:>13}" for name in SORTERS)]
    for size in sizes:
        for shape, data in make_inputs(size).items():
            row = f"{size:>8} {shape:<11}"
            for sorter in SORTERS.values():
                row += f"{best_time(sorter, data, repeat) * 1000:>11.3f}ms"
            lines.append(row)
    return lines


def main(argv: Sequence[str] = ()) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--sizes", type=int, nargs="+", default=[1_000, 10_000])
    parser.add_argument("--repeat", type=int, default=3)
    args = parser.parse_args(list(argv) if argv else None)
    print("\n".join(run(args.sizes, args.repeat)))


if __name__ == "__main__":
    main()
