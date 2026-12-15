# Exercise 05 — Backend Memory Management

[Lesson 02 — Python Memory Management](../../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md) · Completed in guided mode

## Objective

Show how a service can keep too much data alive, then keep memory use bounded in a customer cache and a record import.

## Functional requirements and inputs

The three scenarios and their behavior are recorded in the earlier review. The current implementation and checks supply the exact fixtures.

1. **Request history.** Pass 100,000 request IDs starting at 0 to `process_request`. Each call creates a record like `{"id": 0, "status": "completed"}` and keeps it in `request_history`. Compare retained counts and traced memory before collection, after collection, and after clearing the list.
2. **Customer cache.** Pass customer IDs 0 through 99999 to `cache_customer`. Each entry represents a customer, for example `{"id": 99999, "name": "Customer 99999"}`. Limit `cache` to 1,000 entries. An access to an existing ID returns the same object and preserves insertion order. At capacity, a new ID removes the earliest inserted key. This is first in, first out (FIFO).
3. **Record import.** Generate one record at a time, using the same ID and customer name shape. Send records in groups of up to 1,000 to a simulated database write. Count the records and groups before clearing each batch. Send any partial final batch. Empty input produces no writes.

## Expected results and edge cases

| Check | Expected result |
| --- | --- |
| Retained request records before collection, after collection, and after clearing | `100000`, `100000`, then `0` |
| Current traced memory after clearing | Lower than before clearing. Exact bytes vary. |
| Cache after 100,000 distinct IDs | 1,000 entries. Oldest ID 99000 and newest ID 99999. |
| Later access to 99000 | Same object and same key order. |
| Insert 100000 after that access | 99000 is gone, 99001 is oldest, and 100000 is newest. |

| Input records for import | Batches | Last batch size |
| ---: | ---: | ---: |
| 100,000 | 100 | 1,000 |
| 100,500 | 101 | 500 |
| 500 | 1 | 500 |
| 0 | 0 | No write |

## Completion criteria

Show why collection leaves the request records reachable, prove that the cache evicts by insertion order, and show all four import results. Run the supplied checks. The database operation is a print simulation. The exercise supplies no evidence of production memory usage or database behavior.

## Source and limits

The [implementation](main.py), [checks](test_main.py), [backend memory notes](../../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md#11-memory-efficient-backend-design), and [assessment record](../../../assessments/phase-01-python-foundations/lesson-02-memory-management-assessment.md) support the scenarios. The full original prompt and any required print layout were not recovered. The exact memory thresholds and source replacement technique come from the test script.

## Run the exercise

From the repository root, use the existing virtual environment.

```sh
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-05-backend-memory-management/main.py
```

## Run the automated tests

```sh
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-05-backend-memory-management/test_main.py
```

## Historical review — 2026-12-03

| Scenario | Source assertions | Runtime assertions passed |
| --- | ---: | ---: |
| A — Reachable retention | 7 | 7 |
| B — FIFO cache | 14 | 14 |
| C — Standard batch | 6 | 6 |
| C — Three edge cases | 6 | 18 |
| **Total** | **33** | **45** |

**Scenario A.** The retained count was 100,000 before and after collection, then zero after clearing the list. The global list kept every dictionary reachable until clearing. Memory figures vary with the process and measurement overhead.

| Observation | Before collection | After collection | After clearing |
| --- | ---: | ---: | ---: |
| Learner's historical traced bytes | 22,391,552 | 22,391,616 | 18,256 |
| Codex direct-run traced bytes | 22,391,552 | 22,391,840 | 18,584 |

**Scenario B.** The cache identity, order, and eviction checks matched the expected results above. FIFO follows insertion order. LRU follows access recency. Updating the value for an existing built-in dictionary key leaves its insertion position unchanged.

**Scenario C.** The direct trace observed records generated one at a time and both the cache and batch peaked at 1,000 entries. The record and batch counters were updated before each of the 100 standard batch clears.

The four batch cases matched the expected results above. The default case runs the actual script. The edge cases split the source at its Scenario C heading, substitute the record count in memory, and execute that section in a fresh namespace. This exercises the learner's loop and checks the emitted group sizes and final state. It depends on the exact heading and assignment text (`test_main.py:137–171`) and does not exercise a callable import API or interactions with the rest of `main.py`. Insertion is a print simulation. The suite offers no evidence about PostgreSQL, real transactions, concurrent calls, or production memory.

**Review.** No blocking defect in the demonstrated cases. The reachable history is intentionally unbounded for the leak demonstration. For reusable code, accept a record iterator, batch limit, and insertion callback so edge cases can exercise an ordinary interface. Consider cache weight and mutability if adapting the cache for production. The suite has no separate expected-exception checks.
