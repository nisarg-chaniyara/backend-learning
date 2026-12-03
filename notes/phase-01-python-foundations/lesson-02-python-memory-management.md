# Phase 1, Lesson 2 — Python Memory Management

## Objectives and prerequisites

Use the [Lesson 1 reference model](lesson-01-python-execution-and-object-fundamentals.md) to explain when objects stay alive, why process memory can remain high after cleanup, and how to bound a backend's memory use. The examples use the standard library unless a tool is explicitly marked optional. Run them separately with the [workspace Python instructions](../../README.md#run-python-examples).

## 1. What memory management does

A backend worker, the process that handles requests, needs room for request data, responses, and records. Python makes room when it creates an object. It can reuse that space after the object is no longer reachable. Your code controls which references it keeps and how much data it accepts or queues.

| Question | What governs it |
| --- | --- |
| Can the program still reach this object? | Python names, containers, attributes, and other references. |
| When does the runtime reclaim an unreachable object? | The implementation. CPython uses reference counting supplemented by cyclic collection. |
| When does the operating system see fewer resident pages? | Allocators, the operating system, and the rest of the process workload. |

An object retained by a global list stays usable and occupies memory even after a request finishes. Draw the path from the global name to the object when diagnosing retention.

## 2. The call stack, frames, heap, and object lifetime

When one Python function calls another, Python keeps track of where each call should continue. The **logical Python call stack** shows those calls and their order. Each call has a **frame** that holds its local references and where it will resume.

The **native machine stack** is storage a thread uses while running native instructions. CPython manages ordinary Python frames in its own storage and can expose a frame object when a debugger inspects it. Python code can rely on the behavior of calls and returns. The exact placement of frames is an implementation detail.

Python can create objects as the program runs. The storage for those objects is called the **heap**. A local name often points to an object on the heap. Returning that object lets the caller keep it alive. This is the learner's customer example. The diagram shows references and call order at a high level.

```text
Before return
caller frame
  └─ create_customer frame
       customer ──→ dictionary {"id": 101, "name": "John"}

After return and assignment
caller frame
  result ─────────→ same dictionary
  create_customer has finished
```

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

1. The call creates a dictionary and binds the local name `customer` to it.
2. `return customer` passes a reference to that same dictionary to the caller.
3. The caller binds `result` to it, so the dictionary stays alive and can still be printed after the call ends.

A common mistake is to assume every object created inside a function dies when it returns. A backend helper can return a customer dictionary to the request handler. Later, a long-lived cache or a saved error traceback can retain data beyond the request.

## 3. Allocation, object overhead, and list growth

Python sets aside space when it creates an object. This is **allocation**. Some space holds the data, and some holds bookkeeping such as type information. That extra space is **object overhead**. A list also has a row of slots that hold references to its items. **Length** is the number of slots in use. **Capacity** is the number the list has room for.

```python
import sys

numbers = []

for i in range(1, 11):
    numbers.append(i)
    print(len(numbers), sys.getsizeof(numbers))
```

Output checked on CPython 3.14.9.

```text
1 88
2 88
3 88
4 88
5 120
6 120
7 120
8 120
9 184
10 184
```

The loop adds one item and checks the list's own size. The learner also observed 56 bytes for the empty list before the loop, which was checked separately. This table groups the outputs where the size stays the same.

| Length | Shallow size in bytes | Capacity in this run |
| --- | ---: | ---: |
| 0 | 56 | 0 |
| 1–4 | 88 | 4 |
| 5–8 | 120 | 8 |
| 9–10 | 184 | 16 |

Conceptual slots at the first length after each growth. A dot is a spare slot.

```text
length 1   capacity 4    [1 · · ·]
length 5   capacity 8    [1 2 3 4 5 · · ·]
length 9   capacity 16   [1 2 3 4 5 6 7 8 9 · · · · · · ·]
```

CPython often reserves spare slots when it grows a list. This is **over-allocation**. When space is available, an append fills one slot. When a resize has to move the backing array, it can copy references to existing items. It leaves the items themselves in place. One such append can take **O(n)** time in the worst case, meaning the work can grow with the list length. Across a long run of appends, occasional resize work averages out to **amortized O(1)** time per append.

The exact byte counts and growth steps are observations for this CPython build. `sys.getsizeof(numbers)` measures the list and its own slots. The referenced integers have their own storage. For a backend import, the size of the record dictionaries matters as well as list capacity.

## 4. Reference counting and temporary references

A **strong reference** helps keep its target alive. In CPython, an ordinary object can be released when its reference count reaches zero. This example uses the learner's list, two names, and a dictionary entry to show what happens when references go away.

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

References between the calls, before the temporary inspection reference is added:

```text
Before deletion   a ───────┐
                  b ───────┼──→ list [10, 20, 30]   (3)
                  c.data ──┘
After del b       a ───────┬──→ same list           (2)
                  c.data ──┘
After del a       c.data ─────→ same list           (1)
After del c       no remaining owner of this list   (0)
```

Passing the list to `getrefcount()` adds one temporary argument reference in this run. Each print therefore reports one more than the number of links shown. Deleting `c` releases the dictionary and its link to the list. This scope has no other owner left. Counts vary with implementation and how the value is used. In a backend, look for owners such as cache entries and pending tasks when objects live too long.

## 5. Deallocation, allocator reuse, and operating-system memory

When CPython releases an object, its storage can be used again. This is **deallocation**. An **allocator** manages that space. It may hold on to a memory region when part of the region still holds live objects or when it expects to use the space again. The operating system can still count that memory as resident. A single high reading after a busy period tells less than repeated growth under the same workload.

```text
Object becomes unreachable
  → runtime can reclaim object storage
  → allocator can reuse the free block
  → some pages may later be released or reclaimed by the operating system
```

The tracing example under [profiling](#10-memory-profiling) shows a decrease in active traced allocations after references are released. It establishes a measurement about those allocations only. A worker that briefly processes a large upload can keep capacity for later work while its per-request Python objects are already gone.

## 6. Deleting a name, binding None, and clearing a container

| Operation | What changes |
| --- | --- |
| `del name` | Removes the name binding. Other references can still reach the original object. |
| `name = None` | Keeps the name and binds it to the absence value None. Other references are unchanged. |
| `name.clear()` | Empties the existing list in place and releases the list's references to its items. Every alias sees the empty list. |

Each example starts with a fresh list and two names for it. Predict what `b` will show in each case.

```python
a = [10, 20, 30]
b = a
del a
print(b)
```

Output checked on CPython 3.14.9.

```text
[10, 20, 30]
```

`del a` removes the binding. `b` still reaches the list. Accessing `a` at this point would raise `NameError`.

```python
a = [10, 20, 30]
b = a
a = None
print(a, b)
```

Output checked on CPython 3.14.9.

```text
None [10, 20, 30]
```

`a = None` makes `a` point to `None`. `b` keeps pointing to the list.

```python
a = [10, 20, 30]
b = a
a.clear()
print(a, b, a is b)
```

Output checked on CPython 3.14.9.

```text
[] [] True
```

`a.clear()` removes the list's references to its items. Both names still reach the same, now empty, list.

```text
Start    a ──┐
             ├──→ [10, 20, 30]
         b ──┘
del a    b ─────→ [10, 20, 30]   a has no binding
a=None   b ─────→ [10, 20, 30]   a points to None
a.clear  a,b ───→ []             same list
```

In a batch importer, clear a batch after its consumer has finished. If a background task needs the list later, give it its own batch or agree clearly on who owns the list.

## 7. Circular references and collection

A **reference cycle** forms when following references brings you back to where you started. In this learning example, two lists point to each other. Each keeps a reference to the other after the outside names go away. CPython's cycle collector can find the pair because the rest of the program can no longer reach it.

```python
import gc

gc.disable()
gc.collect()

a = []
b = []

a.append(b)
b.append(a)

del a
del b

print(gc.collect())

gc.enable()
```

Output checked on CPython 3.14.9.

```text
2
```

```text
1. Create lists     a ──→ list A []       b ──→ list B []
2. Add links        a ──→ list A ───────→ list B ←── b
                           ↑                 │
                           └─────────────────┘
3. Remove names           list A ───────→ list B
                           ↑                 │
                           └─────────────────┘
                    one incoming strong reference per list
4. Run collector   both unreachable lists can be reclaimed
```

1. Disabling the automatic collector lets us choose when the cycle is collected. The first explicit collection clears unrelated garbage in this isolated run.
2. Each append creates one link. Removing only `a` would leave both lists reachable through `b`.
3. Removing both names leaves only the internal links. Reference counting alone cannot clear them.
4. `gc.collect()` finds the isolated pair. It reports two objects, even though they form one cycle. The result counts collected and uncollectable objects it finds. Other unreachable objects can change the count in a larger process.

Automatic cycle collection is normally on in a fresh process. For a diagnostic inside a larger program, save `gc.isenabled()` before changing it and restore the previous setting in `finally`. That block runs even if an error happens.

## 8. Generational garbage collection in Python 3.14

Generational collection groups tracked objects by how long they have survived collection. Collecting younger objects more often avoids frequently rechecking long-lived objects. The policy applies to the cyclic collector's tracked objects and is not a rule about when all Python values are deallocated.

This is a simple view of the three-generation model in the reviewed CPython version. The arrows show the idea of survival. They leave out scheduling and internal rules.

```mermaid
flowchart LR
    young["Young tracked objects"] -->|"Survive a collection"| middle["Middle generation"]
    middle -->|"Survive a later collection"| old["Older tracked objects"]
```

| CPython version | Generation behavior |
| --- | --- |
| 3.14.0 through 3.14.4 | Generation 1 was removed. The argument 1 requested an incremental collection. The third threshold was ignored. |
| 3.14.5 onward in the 3.14 series | The middle generation and third threshold were restored. Collecting generation 1 collects through the middle generation. |
| Local 3.14.9, with the Global Interpreter Lock (GIL) enabled | A local diagnostic observed tracked objects in generation 1 and a separate middle-generation collection counter increment. |

The tagged documentation records the historical changes. For a default full collection use `gc.collect()`. Inspect per-generation statistics for diagnostics. The lesson defers collector algorithms, tuning thresholds, and internal promotion experiments. [CPython 3.14.9 garbage collection documentation](https://raw.githubusercontent.com/python/cpython/v3.14.9/Doc/library/gc.rst)

```python
import gc

print([i for i, _ in enumerate(gc.get_stats())])
print(len(gc.get_threshold()))
```

Output checked on CPython 3.14.9.

```text
[0, 1, 2]
3
```

This shows the available statistics and threshold slots. Those alone do not prove a working middle generation, since older 3.14 APIs could still expose three entries. The review checked tracked membership and the counter changes separately.

## 9. Backend memory leaks

In a **logical memory leak**, the program keeps objects long after it needs them. A global request history, a cache with no limit, or a growing queue can cause this. A **resource leak** keeps a resource open too long, such as a socket, file, or database connection. Open resources can hit their own limits even when Python memory looks steady.

Run the learner's full [Exercise 05 script](../../exercises/phase-01-python-foundations/exercise-05-backend-memory-management/main.py) from the repository root. Its three scenarios are the examples for this section and [the cache and batch work](#11-memory-efficient-backend-design).

```sh
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-05-backend-memory-management/main.py
```

In Scenario A, `process_request()` makes one dictionary and appends it to `request_history`. The function returns, but the list keeps the dictionary alive. After 100,000 calls, `gc.collect()` leaves all 100,000 dictionaries in the list. `request_history.clear()` drops the list's references. The list itself stays alive and is empty.

```text
Repeated requests ──→ request_history ──→ 100,000 dictionaries
Run collection    ──→ same list       ──→ same 100,000 reachable dictionaries
Clear history     ──→ empty list          zero retained request entries
```

The learner's historical observations are memory readings from one run. Exact readings vary. The [exercise review](../../exercises/phase-01-python-foundations/README.md#exercise-05--backend-memory-management) also preserves Codex's earlier separate run.

| Point in the learner's run | Requests retained | Current traced bytes |
| --- | ---: | ---: |
| Before collection | 100,000 | 22,391,552 |
| After collection | 100,000 | 22,391,616 |
| After clearing | 0 | 18,256 |

For request logs, keep a bounded history or send records to a system that owns long-term storage. Look for the live reference that keeps the data, then compare repeated runs under the same workload.

## 10. Memory profiling

| Tool or metric | What it measures |
| --- | --- |
| `sys.getsizeof()` | Bytes attributed directly to one Python object, which can include its own storage and bookkeeping. Referenced objects have their own sizes. |
| `gc` | Tracked objects and collection statistics. This is a diagnostic view of cycle collection. |
| `tracemalloc` | Current and peak traced allocations and the locations recorded for them. Some native allocations will be outside the trace. |
| RSS | Resident set size. Resident memory pages attributed to the process. This value can include shared resident pages. |
| VSZ | Virtual memory size. Address space mappings and reservations, including regions that are currently nonresident. |
| `ps` | An operating system command that can report process metrics for a process ID. Confirm platform units. The macOS-style example below commonly reports KiB. |
| `psutil` | An optional third-party package. Its Process memory information interface exposes RSS and VMS in bytes on supported platforms. VMS is its virtual memory size field. |

**Current traced memory** is the size of traced blocks still allocated. **Peak traced memory** is the highest traced total since tracing began or the last peak reset. **Native allocations** can come from code such as a C library. Tracing covers the blocks that the runtime or a library reports to it. Process RSS includes resident pages beyond those blocks, including shared pages.

### The memory profiling interview scenario

These numbers are illustrative interview values in megabytes (MB). They are not production measurements or outputs from the next example.

| Measurement | Initially | After load | After cleanup |
| --- | ---: | ---: | ---: |
| Process RSS | 200 MB | 800 MB | 780 MB |
| Tracemalloc current memory | 50 MB | 600 MB | 100 MB |

```text
                     Initially     After load     After cleanup
Process RSS            200 MB ─────── 800 MB ─────── 780 MB
Current traced          50 MB ─────── 600 MB ─────── 100 MB
```

After cleanup, the traced total falls sharply. RSS stays near its earlier high. The allocator may keep pages to reuse. Native allocations and shared pages can also affect RSS. The readings alone do not identify the cause. The traced total is still above its starting point, so check that difference too.

1. Start tracing before a repeatable workload. Record RSS and current traced memory before load, after load, and after cleanup.
2. Compare allocation snapshots with `after.compare_to(before, "lineno")` to find lines with blocks that remain allocated.
3. Repeat the same workload. If the traced total stabilizes while RSS keeps rising, also check native allocations, memory mappings, and allocator reuse. Track open files or connections separately if resources may be leaking.

```python
import tracemalloc

tracemalloc.start()
try:
    records = [bytearray(1024) for _ in range(300)]
    before, peak_before = tracemalloc.get_traced_memory()
    records.clear()
    after, peak_after = tracemalloc.get_traced_memory()
    print(after < before)
    print(peak_after >= peak_before)
finally:
    tracemalloc.stop()
```

Output checked on CPython 3.14.9.

```text
True
True
```

The allocation phase keeps buffers in the list. Clearing drops those references and current traced memory falls in this run. Peak is the traced high-water mark since tracing began or the last peak reset. This example compares relative values so it avoids assuming a byte count.

```sh
ps -p PID -o rss= -o vsz=
```

Replace `PID` with the process ID of the worker. The output contains RSS and VSZ columns whose values vary. If psutil is already available in an approved environment, `psutil.Process(pid).memory_info()` returns process metrics for the given process. The sandbox blocked the `ps` probe here and psutil was absent, so both interfaces remain unverified locally. No installation was needed for the Python examples.

## 11. Memory-efficient backend design

### Bound cache retention

A cache keeps data for later use. Limit how many entries it can hold and account for how large each entry can be. A time-to-live policy expires old entries. A separate capacity limit bounds the number or size of entries.

Exercise 05 uses a dictionary with room for 1,000 customers. The loop accesses IDs 0 through 99999. When a new ID arrives and the cache is full, `next(iter(cache))` finds the first inserted key still present. The function deletes that entry and saves the new one. The final cache has 1,000 entries. The oldest retained ID is 99000, and the newest is 99999. The test checks that hitting 99000 returns the existing dictionary and keeps it first. Adding 100000 then evicts 99000.

**FIFO** means first in first out. It evicts by insertion order. **LRU** means least recently used. It evicts by when an entry was last used. This smaller diagram shows how the same hit affects the two policies. Exercise 05 implements FIFO.

```text
Read left to right from the next eviction candidate.
                                      Hit A              Insert D when full
FIFO   [A, B, C] by insertion   →   [A, B, C]      →   [B, C, D]   evicts A
LRU    [A, B, C] by last use    →   [B, C, A]      →   [C, A, D]   evicts B
```

Built-in dictionaries keep insertion order. A cache hit reads the entry. Writing a different value at the same key also keeps that key in place. Deleting and reinserting the key puts it at the end. This small example isolates that rule.

```python
cache = {"A": 1, "B": 2}
cache["A"] = 10
print(list(cache))
del cache[next(iter(cache))]
cache["C"] = 3
print(list(cache))
```

Output checked on CPython 3.14.9.

```text
['A', 'B']
['B', 'C']
```

Changing the first value keeps its insertion position. The example evicts the earliest inserted key before adding a new one. A recency-sensitive implementation would move a key on access. Treat a returned cached dictionary as shared state when deciding whether a caller may mutate it.

### Stream and batch large inputs

**Streaming** reads or produces records one at a time. **Batch processing** groups them for one write or other unit of work. Exercise 05 uses the same idea a comma-separated values (CSV) file reader could use. Its loop creates one customer dictionary per ID.

```mermaid
flowchart LR
    source["CSV or record source"] --> batch["Batch of up to 1,000 records"]
    batch --> insert["Simulated database insertion"]
    insert --> count["Update record and batch counters"]
    count --> clear["Clear batch"]
    clear --> nextbatch["Read the next batch"]
```

1. The loop appends each record to `batch`. It calls `insert_into_database(batch)` when the batch reaches 1,000. In this exercise that function prints the group size.
2. It adds the batch length to `total_processed` and increments `total_batches` before calling `batch.clear()`. Clearing first would lose the length needed for the counter.
3. At the end, it sends any records still in the batch. The tested 100,500-record case sends 100 groups of 1,000 plus one group of 500, for 101 batches. Empty input sends no batches.

Choose a production batch size by measuring record sizes, memory use, and database write time. A **transaction** groups writes so they can succeed or fail together. Save a **checkpoint**, a durable record of progress, with the committed write when possible. Design retries so reprocessing a committed batch does not duplicate its effects. Exercise 05 simulates the write. It makes no PostgreSQL connection and verifies no real transaction behavior.

### Release resources predictably

A **context manager** can release a resource on normal completion and when an exception leaves its scope. Use `with` for files or library managers with documented cleanup. Follow the database driver's transaction and connection ownership rules. Set limits on queued work, open connections, and buffers as well as Python objects.

```python
from io import StringIO

with StringIO("row-1\nrow-2\n") as source:
    for line in source:
        print(line.strip())
print(source.closed)
```

Output checked on CPython 3.14.9.

```text
row-1
row-2
True
```

This is a small in-memory demonstration of context-managed cleanup. For large files, a real file iterator can supply one line at a time without putting every line in a Python list.

## Review and learning status

When debugging memory, identify what holds the reference, check whether the workload repeats with stable bounds, and choose a measurement that answers the question. The conceptual and interview scores were supplied by ChatGPT and reported by the learner. Exercises 04 and 05 were guided, with ChatGPT-authored tests. Independent test writing and collector tuning remain deferred. [Learning progress](../../PROGRESS.md) · [Exercise verification](../../exercises/phase-01-python-foundations/README.md) · [Assessment](../../assessments/phase-01-python-foundations/lesson-02-memory-management-assessment.md) · [Interview preparation](../../interview-preparation/phase-01-python-foundations/lesson-02-interview-preparation.md)

## Technical references

Checked on 2026-12-03 against the official Python 3.14 documentation and version-tagged CPython sources as indicated.

- Garbage collection API and 3.14.5 changes. [CPython v3.14.9 documentation source](https://raw.githubusercontent.com/python/cpython/v3.14.9/Doc/library/gc.rst)
- Temporary references, immortal objects, and shallow size measurements. [Python 3.14 sys documentation](https://docs.python.org/3.14/library/sys.html)
- Tracing, snapshots, and optional native allocation domains. [Python 3.14 tracemalloc documentation](https://docs.python.org/3.14/library/tracemalloc.html)
- Heap and allocator layers. [Python 3.14 memory management](https://docs.python.org/3.14/c-api/memory.html)
- List resizing and references. [CPython v3.14.9 list source](https://raw.githubusercontent.com/python/cpython/v3.14.9/Objects/listobject.c)
- Interpreter frame storage. [CPython v3.14.9 thread-state source](https://raw.githubusercontent.com/python/cpython/v3.14.9/Python/pystate.c) and [frame structures](https://raw.githubusercontent.com/python/cpython/v3.14.9/Include/internal/pycore_interpframe_structs.h)
- Dictionary insertion order. [Python 3.14 built-in types](https://docs.python.org/3.14/library/stdtypes.html#mapping-types-dict)

The platform `ps` interface and optional psutil execution remain pending local confirmation.

## Verification

At Lesson 2 completion on 2026-12-03, all 19 examples in that edition passed, with 11 in the notes and 8 in the interview guide.

During the documentation quality pass, the inline verifier ran each current example in a fresh `.venv/bin/python -I -B -` process. All 18 matched the displayed output, with 11 in the notes and 7 in the guide. Eleven code examples were new or changed. The interview batch prediction now uses the learner's Exercise 05 results. The actual Exercise 05 script and both guided suites also passed on the same CPython 3.14.9 installation. The platform-dependent `ps` example remains outside the Python count.
