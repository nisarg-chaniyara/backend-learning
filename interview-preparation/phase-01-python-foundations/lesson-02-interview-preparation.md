# Lesson 2 interview preparation — Python Memory Management

All eight topics were completed with ChatGPT, as reported by the learner. The [lesson notes](../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md) explain the mechanisms and version details. Predict each example's output before reading the recorded result.

## ChatGPT interview results

These scores were reported by the learner. The learner corrected the reference-counting prediction from `3, 2, 2` to `4, 3, 2`. Codex verified the code examples separately.

| Topic | First attempt | Final |
| --- | ---: | ---: |
| Python memory management | 10/10 | 10/10 |
| Stack vs heap memory | 9.5/10 | 9.5/10 |
| Reference counting | 8.5/10 | 10/10 |
| Garbage collection and circular references | 10/10 | 10/10 |
| List over-allocation | 10/10 | 10/10 |
| Backend memory leaks | 10/10 | 10/10 |
| Memory profiling and RSS | 10/10 | 10/10 |
| Memory-efficient backend architecture | 9.5/10 | 9.5/10 |
| **Total** | **77.5/80 (96.875%)** | **79/80 (98.75%)** |

## 1. Python memory management

**Interview question.** How does Python manage memory? Can the application still cause a leak?

**Short answer.** Python makes space for objects and can reclaim it after they become unreachable. Code can still leak memory by keeping references it no longer needs.

**Technical explanation.** CPython counts references and also looks for unreachable cycles. An allocator can reuse reclaimed space inside the process. A global list can keep growing because each entry is still reachable. [The request history example](../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md#9-backend-memory-leaks)

**Predict the output.** What does this example print, and why?

```python
import gc
history = [{"request": 1}]
gc.collect()
print(len(history))
history.clear()
print(len(history))
```

Output checked on CPython 3.14.9.

```text
1
0
```

**Walkthrough.** The collection preserves reachable objects. Clearing history removes its entry and releases that reference.

**Common misconception.** Calling the collector regularly cannot repair an unbounded global history.

**Backend application.** Bound recent request telemetry or move persistent history to an owned storage system.

**Follow-up.** Does freeing a Python object immediately lower resident set size (RSS)? It can stay steady when the allocator keeps the memory for later use.

## 2. Stack vs heap memory

**Interview question.** What is the difference between a Python frame and the native stack? Can a local object outlive a call?

**Short answer.** A Python frame keeps track of a call. A returned object stays alive if the caller keeps a reference.

**Technical explanation.** The logical call stack shows which functions called each other. The native machine stack is storage used while a thread runs native instructions. CPython manages Python frame storage. Returned objects can outlive their frames. [Customer example and frame diagram](../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md#2-the-call-stack-frames-heap-and-object-lifetime)

**Predict the output.** What does this example print, and why?

```python
def create_customer():
    customer = {
        "id": 101,
        "name": "John"
    }
    return customer

result = create_customer()
print(result)
```

Output checked on CPython 3.14.9.

```text
{'id': 101, 'name': 'John'}
```

**Walkthrough.** The function creates a dictionary. Returning it lets the caller bind `result` to that same object.

**Common misconception.** A Python call frame is not necessarily placed on the native machine stack.

**Backend application.** Returning a parsed payload allows later processing. Saving a traceback for later can also extend the lifetime of referenced objects.

**Follow-up.** What could keep a frame and its locals alive? An error traceback can hold the frame after the call ends.

## 3. Reference counting

**Interview question.** What keeps an object alive? Why can `getrefcount()` show more references than the visible names?

**Short answer.** A strong reference keeps its target alive. The inspection call generally adds a temporary argument reference.

**Technical explanation.** In this run, the two names and the dictionary entry give three lasting references. The inspection call adds one temporary reference. Removing the names drops the readings to three and then two. [Reference diagram](../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md#4-reference-counting-and-temporary-references)

**Predict the output.** What does this example print, and why?

```python
import sys
a = [10, 20, 30]
b = a
c = {"data": a}
print(sys.getrefcount(a))
del b
print(sys.getrefcount(a))
del a
print(sys.getrefcount(c["data"]))
del c
```

Output checked on CPython 3.14.9.

```text
4
3
2
```

**Walkthrough.** `del b` and `del a` remove one name each. The dictionary keeps the list alive during the last print. `del c` removes the final owner in the example.

**Common misconception.** Counting only names misses container references and temporary references.

**Backend application.** Inspect why a retained request still has an owner, such as a pending callback or an entry in a worker cache.

**Follow-up.** Can deleting the final visible name free a cycle? The cyclic collector can reclaim isolated cycles whose internal references keep their reference counts above zero.

## 4. Garbage collection and circular references

**Interview question.** How does CPython reclaim a cycle? What does `gc.collect()` return?

**Short answer.** The collector can reclaim a group of objects that only reach one another. It reports how many objects it found, including any it could not collect.

**Technical explanation.** The two lists still have one incoming reference each after their names are removed. Once no outside live reference can reach them, the collector can reclaim the pair. [Cycle diagram and version history](../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md#7-circular-references-and-collection)

**Predict the output.** What does this example print, and why?

```python
import gc
gc.disable()
try:
    gc.collect()
    a, b = [], []
    a.append(b)
    b.append(a)
    del a, b
    print(gc.collect())
finally:
    gc.enable()
```

Output checked on CPython 3.14.9.

```text
2
```

**Walkthrough.** With no external name, the isolated pair contributes two objects in this fresh run. Automatic cyclic collection is restored for the standalone example.

**Common misconception.** Two collected objects do not imply two separate cycles.

**Backend application.** Inspect what holds task or session data. A globally reachable cycle still needs its external owner released.

**Follow-up.** What changed in CPython 3.14.5? Generation 1 and the third threshold returned. On the reviewed 3.14.9 runtime, collecting generation 1 targets the middle generation along with younger objects.

## 5. List over-allocation

**Interview question.** Why does a list's memory size grow in steps? Does resizing copy all elements?

**Short answer.** CPython leaves spare list slots, so most appends can fit without a resize. A resize can move references while leaving the objects in place.

**Technical explanation.** The length counts items. The capacity counts slots. A single resize can take work that grows with the list length, while appends average constant work over a long sequence. [Learner's list growth experiment](../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md#3-allocation-object-overhead-and-list-growth)

**Predict the output.** In the learner's experiment, does the shallow size change between the fourth and fifth append?

```python
import sys
numbers = []
for i in range(1, 6):
    numbers.append(i)
    if i >= 4:
        print(len(numbers), sys.getsizeof(numbers))
```

Output checked on CPython 3.14.9.

```text
4 88
5 120
```

**Walkthrough.** The first four items fill the available slots. The fifth append grows the backing array on this runtime.

**Common misconception.** `getsizeof()` reports the list and its own storage. Each item has its own size.

**Backend application.** For a large import, measure the batch's retained records and buffers as well as its list overhead.

**Follow-up.** Can code assume a particular capacity growth sequence? No. It depends on the Python implementation, version, and allocation path.

## 6. Backend memory leaks

**Interview question.** How do logical memory leaks differ from resource leaks?

**Short answer.** A logical memory leak retains objects the application no longer needs. A resource leak leaves a handle, socket, or connection open.

**Technical explanation.** A queue with no limit can keep records alive long after the producer finishes. An open handle can use up the worker's file or connection limit. To solve the first problem, find who owns the records. To solve the second, make cleanup reliable.

**Predict the output.** What does this example print, and why?

```python
from io import StringIO
with StringIO("sample") as handle:
    print(handle.closed)
print(handle.closed)
```

Output checked on CPython 3.14.9.

```text
False
True
```

**Walkthrough.** The context manager closes the in-memory handle when execution leaves the block. A comparable file pattern closes a real file descriptor.

**Common misconception.** Rising RSS alone does not prove a resource leak, and a low traced allocation count does not rule one out.

**Backend application.** Watch heap growth and connection counts independently during repeated request workloads.

**Follow-up.** How would you test whether a cache retains too much memory? Repeat a fixed workload and check both cache entries and retained bytes. Verify eviction and investigate the owners of any objects that continue accumulating.

## 7. Memory profiling and RSS

**Interview question.** Why can RSS rise while the traced Python allocation count stays flat?

**Short answer.** RSS counts memory pages the process has in RAM. `tracemalloc` counts the allocations it can track.

**Technical explanation.** RSS can include shared pages. A native library may allocate outside the trace, and an allocator may keep freed space for reuse. Review the example where traced memory dropped from 600 MB to 100 MB while RSS stayed near 800 MB. Those values are illustrative. [Interview measurements and investigation steps](../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md#the-memory-profiling-interview-scenario)

**Predict the output.** What does this example print, and why?

```python
import tracemalloc
tracemalloc.start()
try:
    data = [bytearray(4096) for _ in range(20)]
    before, peak = tracemalloc.get_traced_memory()
    data.clear()
    after, later_peak = tracemalloc.get_traced_memory()
    print(after < before, later_peak >= peak)
finally:
    tracemalloc.stop()
```

Output checked on CPython 3.14.9.

```text
True True
```

**Walkthrough.** Clearing releases the traced buffers here. The peak remains a high-water mark even after current traced memory decreases.

**Common misconception.** Tracemalloc does not automatically capture every native allocation, and RSS is not private Python memory.

**Backend application.** Use allocation snapshot differences alongside process RSS and workload metrics when a worker grows.

**Follow-up.** What does virtual memory size (VSZ) add? It includes address space reserved for the process even when part of that space is outside RAM.

## 8. Memory-efficient backend architecture

**Interview question.** How would you import a large dataset without keeping it all in memory?

**Short answer.** Read records as needed and write groups with a size limit. Save committed progress so a retry can resume safely.

**Technical explanation.** Choose batch size by measuring memory, write speed, and transaction cost. A transaction groups database changes. Make retries idempotent, meaning repeating the same work has the same intended result. Set cache limits with both entry count and size in mind. [Exercise 05 batch walkthrough](../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md#stream-and-batch-large-inputs)

**Predict the output.** Exercise 05 tested 100,500 records with a group size of 1,000. How many groups did it write, and how large was the last one?

**Walkthrough.** The tested run writes 100 full groups and one final group of 500 records. The counters include all 101 groups. The database write is simulated.

**Common misconception.** A generator cannot keep memory bounded if the consumer accumulates all its output.

**Backend application.** For a real import, commit updates and durable checkpoint progress consistently. On retry, use stable record identity and safe conflict handling.

**Follow-up.** Is a batch size of 1,000 always appropriate? No. Measure typical and largest row sizes, concurrency, latency, memory limits, and database transaction costs.
