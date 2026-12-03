import io
import re
import runpy
import tracemalloc

from contextlib import redirect_stdout
from pathlib import Path


main_path = Path(__file__).with_name("main.py")


# Execute the actual main.py and capture its output.
buffer = io.StringIO()

with redirect_stdout(buffer):
    state = runpy.run_path(str(main_path))

output = buffer.getvalue()


# ==================================================
# Scenario A: Memory Leak Detection
# ==================================================

retained_counts = [
    int(value)
    for value in re.findall(
        r"Retained requests: (\d+)",
        output,
    )
]

memory_values = [
    int(value)
    for value in re.findall(
        r"Current traced memory: (\d+) bytes",
        output,
    )
]

assert retained_counts == [100_000, 100_000, 0]
assert len(memory_values) == 3

before_gc, after_gc, after_clear = memory_values

assert before_gc > 0

# GC should not reclaim the reachable dictionaries.
assert after_gc >= before_gc * 0.90

# Clearing the list should release most traced memory.
assert after_clear < before_gc * 0.10

assert len(state["request_history"]) == 0
assert not tracemalloc.is_tracing()

print("Scenario A: All tests passed")


# ==================================================
# Scenario B: Bounded FIFO Cache
# ==================================================

cache = state["cache"]
cache_customer = state["cache_customer"]
max_cache_size = state["MAX_CACHE_SIZE"]

assert max_cache_size == 1000
assert len(cache) == 1000

assert next(iter(cache)) == 99000
assert next(reversed(cache)) == 99999

assert list(cache) == list(range(99000, 100000))

assert cache[99999] == {
    "id": 99999,
    "name": "Customer 99999",
}


# Test duplicate customer handling.
existing_customer = cache[99000]
original_keys = list(cache)

returned_customer = cache_customer(99000)

assert returned_customer is existing_customer
assert len(cache) == 1000
assert list(cache) == original_keys


# Test FIFO eviction when inserting a new customer.
new_customer = cache_customer(100000)

assert len(cache) == 1000
assert 99000 not in cache
assert next(iter(cache)) == 99001
assert next(reversed(cache)) == 100000

assert new_customer == {
    "id": 100000,
    "name": "Customer 100000",
}

print("Scenario B: All tests passed")


# ==================================================
# Scenario C: Batch Processing
# ==================================================

assert state["total_processed"] == 100_000
assert state["total_batches"] == 100
assert len(state["batch"]) == 0

inserted_sizes = [
    int(value)
    for value in re.findall(
        r"Inserting (\d+) records",
        output,
    )
]

assert len(inserted_sizes) == 100
assert sum(inserted_sizes) == 100_000
assert all(size == 1000 for size in inserted_sizes)

print("Scenario C: Standard batch tests passed")


# ==================================================
# Scenario C: Edge Cases
# ==================================================

source = main_path.read_text(encoding="utf-8")

# Extract the actual Scenario C implementation.
scenario_c_source = source.split(
    "### Scenario C",
    maxsplit=1,
)[1]

# Remove the remainder of the heading line.
scenario_c_source = scenario_c_source.split(
    "\n",
    maxsplit=1,
)[1]


def verify_batch_processing(
    record_count,
    expected_batches,
    expected_sizes,
):
    # Change only the record count in memory.
    modified_source = scenario_c_source.replace(
        "TOTAL_RECORDS = 100_000",
        f"TOTAL_RECORDS = {record_count}",
        1,
    )

    namespace = {}
    captured = io.StringIO()

    with redirect_stdout(captured):
        exec(
            compile(modified_source, str(main_path), "exec"),
            namespace,
        )

    sizes = [
        int(value)
        for value in re.findall(
            r"Inserting (\d+) records",
            captured.getvalue(),
        )
    ]

    assert namespace["total_processed"] == record_count
    assert namespace["total_batches"] == expected_batches
    assert len(namespace["batch"]) == 0

    assert sizes == expected_sizes
    assert sum(sizes) == record_count
    assert all(0 < size <= 1000 for size in sizes)


# Partial final batch.
verify_batch_processing(
    100_500,
    101,
    [1000] * 100 + [500],
)

print("Scenario C: Partial batch test passed")


# Fewer records than batch capacity.
verify_batch_processing(
    500,
    1,
    [500],
)

print("Scenario C: Small batch test passed")


# Empty input.
verify_batch_processing(
    0,
    0,
    [],
)

print("Scenario C: Empty input test passed")


print("\nAll backend memory management tests passed!")