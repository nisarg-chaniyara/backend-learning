### Scenario A — Object lifetime and reference counting
import sys

a = [10, 20, 30]
b = a  # b references the same list object as a
c = {
    "data": a
}

print(sys.getrefcount(a))  # Reference count of a

del b
print(sys.getrefcount(a))  # Reference count of a after deleting b

del a
print(sys.getrefcount(c["data"]))  # Reference count of list after deleting a

del c



### Scenario B — List capacity and memory allocation
numbers = []

# CPython over-allocates list capacity to reduce frequent
# memory reallocations and improve append performance.
for i in range(1, 11):
    numbers.append(i)
    print(f"Length: {len(numbers)}, Size: {sys.getsizeof(numbers)} bytes")




### Scenario C — Circular references and garbage collection
import gc

gc.disable()  # Disable automatic garbage collection
gc.collect()  # Run garbage collection manually

a = []
b = []

a.append(b)
b.append(a)

del(b)
first = gc.collect()  # Run garbage collection manually
print("First collection:", first) # It should be 0 because external reference still exists with a

del(a)
second = gc.collect()  # Run garbage collection manually
print("Second collection:", second)

gc.enable()



### Scenario D — Memory allocation and deallocation
import tracemalloc

tracemalloc.start()
data = []

for i in range(100_000):
    data.append({"id": i, "name": "John"})

current, peak = tracemalloc.get_traced_memory()

print(f"Current: {current / 1024 / 1024:.2f} MiB")
print(f"Peak: {peak / 1024 / 1024:.2f} MiB")

data.clear()

current, peak = tracemalloc.get_traced_memory()

print(f"Current after clear: {current / 1024 / 1024:.2f} MiB")
print(f"Peak after clear: {peak / 1024 / 1024:.2f} MiB")

# Peak memory represents the highest traced memory usage
# since tracing started or the peak was last reset.
# Clearing the list reduces current memory, not peak memory.

tracemalloc.stop()
