import subprocess
import sys
import re
from pathlib import Path


main_path = Path(__file__).with_name("main.py")

result = subprocess.run(
    [sys.executable, str(main_path)],
    capture_output=True,
    text=True,
    check=True,
)

output = result.stdout
lines = output.splitlines()


# ==================================================
# Scenario A: Reference Counting
# ==================================================

reference_counts = [
    int(line) for line in lines if line.isdigit()
]

assert reference_counts == [4, 3, 2]

print("Scenario A: All tests passed")


# ==================================================
# Scenario B: List Capacity
# ==================================================

matches = re.findall(
    r"Length: (\d+), Size: (\d+) bytes",
    output,
)

lengths = [int(length) for length, size in matches]
sizes = [int(size) for length, size in matches]

assert len(matches) == 10
assert lengths == list(range(1, 11))

# Memory size should not decrease while appending.
assert all(
    sizes[i] <= sizes[i + 1]
    for i in range(len(sizes) - 1)
)

# Memory should increase as capacity grows.
assert sizes[-1] > sizes[0]

# Over-allocation allows multiple appends without resizing.
assert len(set(sizes)) < len(sizes)

print("Scenario B: All tests passed")


# ==================================================
# Scenario C: Garbage Collection
# ==================================================

assert "First collection: 0" in lines
assert "Second collection: 2" in lines

print("Scenario C: All tests passed")


# ==================================================
# Scenario D: Memory Profiling
# ==================================================

def extract_memory(label):
    match = re.search(
        rf"^{re.escape(label)}: (\d+\.\d+) MiB$",
        output,
        re.MULTILINE,
    )

    assert match is not None, f"Missing output: {label}"

    return float(match.group(1))


current_before = extract_memory("Current")
peak_before = extract_memory("Peak")

current_after = extract_memory("Current after clear")
peak_after = extract_memory("Peak after clear")

assert current_before > 0
assert current_after >= 0
assert peak_before >= current_before
assert peak_after >= current_after

# Current memory should decrease after clearing.
assert current_after < current_before

# At least 90% reduction in traced memory.
assert current_after < current_before * 0.10

# Peak memory should not decrease without resetting it.
assert peak_after >= peak_before

print("Scenario D: All tests passed")


print("\nAll memory management tests passed successfully!")