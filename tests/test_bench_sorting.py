from benchmarks.bench_sorting import SORTERS, make_inputs, run


def test_make_inputs_shapes_have_requested_size():
    inputs = make_inputs(50)
    assert set(inputs) == {"random", "sorted", "reversed", "few_unique"}
    assert all(len(v) == 50 for v in inputs.values())
    assert inputs["sorted"] == sorted(inputs["random"])
    assert inputs["reversed"] == sorted(inputs["random"], reverse=True)


def test_make_inputs_is_deterministic():
    assert make_inputs(30, seed=7) == make_inputs(30, seed=7)


def test_all_benchmarked_sorters_agree_with_sorted():
    for data in make_inputs(200).values():
        for sorter in SORTERS.values():
            assert list(sorter(list(data))) == sorted(data)


def test_run_reports_one_row_per_size_and_shape():
    lines = run([20, 40], repeat=1)
    assert len(lines) == 1 + 2 * 4
    assert lines[0].split()[2:] == list(SORTERS)
