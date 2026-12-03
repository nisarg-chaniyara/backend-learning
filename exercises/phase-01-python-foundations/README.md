# Phase 1 independent practice

Lesson 1 is [Python Execution Model and Object Fundamentals](../../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md). Save learner implementations and tests in this directory. Use the [exercise template](../../resources/templates/independent-exercise.md) for future assignments.

## Lesson 1 practical exercise plan

| Exercise | Scope | Status |
| --- | --- | --- |
| 01 — Object Identity and References | Object fundamentals, including equality, identity, shared references, and basic assertions. | Completed in guided mode. |
| 02 — Object Manipulation | Mutation, reassignment, shallow and deep copying, tuples, augmented assignment, and memoization. | Completed in guided mode. |
| 03 — Backend Order Management | Manage fictional orders, isolate mutable data, and preserve backups. | Completed. Learner implementation with feedback and ChatGPT-authored tests. |

For independent practice, submit the implementation, learner-authored tests, observed results, and an explanation of the behavior and relevant edge cases. See the [practical assessment requirements](../../assessments/phase-01-python-foundations/README.md).

## Exercise 01 review — 2026-12-01

The learner implemented core scenarios A–E independently and corrected Scenario D using string-to-integer conversion after ChatGPT explained integer constant reuse. ChatGPT supplied the remaining conceptual comments, edge cases, and assertions. [Implementation](exercise-01-object-identity/main.py) · [Assertions](exercise-01-object-identity/test_main.py).

**Verification.** From the repository root, ran `.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-01-object-identity/main.py` and the same command with `test_main.py`. Both exited successfully on CPython 3.14.9. An inline verification run using `.venv/bin/python -E -B -` counted 26 `assert` statements in the syntax tree and traced each once with optimization disabled. All ten scenarios ran as expected. There were zero assertion failures or skips. The import in the test script ran the demonstration, and the printed IDs differed across the two processes in this check.

**Findings.** The comparisons are correct for the stated scope. The initial success banner at `test_main.py:51` reported 24. A change outside this review updated it to 26, and a direct rerun and repeat trace confirmed the updated result. Scenario C's two equal literals at `main.py:49` and `:50` demonstrate shared identity on this runtime. That example alone cannot isolate the small-integer cache from compiler reuse of constants. The CPython identity observations in C and D have only been checked on this version.

**Optional improvements.** A script entry point can keep demonstration output quiet on import when the module becomes reusable. Direct checks for the concrete types printed in H and I would extend the test suite beyond equality and identity. The existing tests cover those comparisons in all ten scenarios. Completion is recorded as partially independent guided practice. Independent test authorship and practical assessment remain pending.

## Exercise 02 review — 2026-12-01

The learner implemented all five scenarios and correctly predicted all three outputs in a separate nested dictionary reference-replacement exercise, as reported by the learner. ChatGPT reviewed the implementation, clarified nested dictionary mutation, revised explanatory comments, and wrote the tests at the learner's request. The learner chose to keep assertions in the test script and leave exception-tracking flags out of the demonstration. The initial tests failed with `AttributeError` because they expected flags absent from `main.py`. The revised tests inspect final objects and use fresh objects for intermediate states and expected exceptions. [Implementation](exercise-02-object-manipulation/main.py) · [Tests](exercise-02-object-manipulation/test_main.py).

**Verification.** From the repository root, ran `.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-02-object-manipulation/main.py` and the same command with `test_main.py`. Both exited with status 0 on CPython 3.14.9. All five scenarios produced the expected behavior, and the test output began with the same demonstration output as the direct run. The test script printed its success banner. An inline run with `.venv/bin/python -E -B -` counted the assertions from the parsed source, recorded their execution in memory, and traced the exception handlers. Optimization was off and `__debug__` was true. All 42 `assert` statements and both separate expected-exception checks ran and passed. The trace separately observed both handled `TypeError` events in the imported demonstration.

| Scenario | Asserts on `main.py` objects | Asserts on fresh test objects | Expected-exception checks on fresh objects |
| --- | ---: | ---: | ---: |
| A — Mutation and reassignment | 3 | 3 | 0 |
| B — Shallow and deep copy | 12 | 0 | 0 |
| C — Augmented assignment | 3 | 3 | 0 |
| D — Tuple immutability | 3 | 6 | 2 |
| E — Deep copy memoization | 9 | 0 | 0 |
| **Total** | **30** | **12** | **2** |

**Findings.** No blockers. The output for Scenario C lacks a header, so it appears after Scenario B without a visual boundary (`main.py:59`). The comments describe the demonstrated built-in objects accurately. The explanation at `main.py:120` could explicitly scope the memo guarantee to one copy operation and these lists and dictionaries, since objects can customize copying. The duplicate names in the test script and demonstration are in separate module namespaces. Qualified names like `main.items` still reach the actual demonstration objects.

**Coverage limits.** The suite verifies final values and identities in all five scenarios. A, C, and D recreate intermediate behavior with fresh objects. Those reproductions can pass even if `main.py` changes how it reaches the same final state. For example, removing the first tuple assignment attempt in `main.py` would leave the same final values and would not fail the current test script. The separate review trace verified that both expected errors occurred in the current implementation. The script also relies on an explicit, unoptimized run and its assertions execute at module import.

**Optional improvements.** Add a Scenario C header for readability. If intermediate behavior becomes part of a regression contract, expose it through a callable interface or check the observable demonstration output. Keep checks in the test file. If the scripts are later reused as modules, put runnable demonstrations behind a script entry point.

Completed in guided mode. Exercise 03 is the independent practical assessment. Independent test authorship and the practical result remain pending.

## Exercise 03 review — 2026-12-01

The learner implemented all five tasks. After feedback, they replaced shallow copies with independent copies, stored calculated amounts in the orders, and applied later changes to the live order instead of the backup. The learner reported that the payment-reference and tuple tasks worked on their first attempt. They independently used generator expressions with `sum()`. Generator expressions were used in practice before formal coverage. Fresh dictionary construction, template copying, and factory functions were discussed as design options. Factory functions were a preview.

ChatGPT authored the tests at the learner's request. Independent test writing is deferred until the testing lessons. This exercise supplies practical coding evidence with feedback and assisted verification. [Implementation](exercise-03-backend-order-management/main.py) · [Tests](exercise-03-backend-order-management/test_main.py).

**Verification.** From the repository root, ran `.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-03-backend-order-management/main.py` and the same command with `test_main.py`. Both exited with status 0 on CPython 3.14.9. All five test groups passed. An inline audit using `.venv/bin/python -E -B -` confirmed `__debug__` was true and optimization was disabled. All 47 source `assert` statements ran, for 56 successful evaluations because some are in loops. The test script's separate expected-`TypeError` check passed on `main.orders`. Tracing also observed the demonstration's own tuple assignment error being handled.

| Record | Product lines | Total quantity | Stored amount | Final status |
| --- | ---: | ---: | ---: | --- |
| Current Order 1 | 2 | 4 | 51,500 | Paid |
| Current Order 2 | 1 | 1 | 20,000 | Processing |
| Historical Order 1 copy | 2 | 3 | 51,000 | Pending |

The default template stayed unchanged. The audit confirmed that Order 1 was pending before the backup, then confirmed after quantity and address changes, then paid through the same dictionary referenced by `payment_order`. The backup kept its earlier quantity, address, amount, and status. Changing Order 2 through the tuple changed its original dictionary. The attempted replacement of a tuple slot raised `TypeError`, and both slots kept their original references.

**Findings.** No blockers for the five supplied requirements. The exercise updates stored totals after the demonstrated changes. A future edit to an item can leave the stored total stale if the recalculation at `main.py:71` is omitted. The test script checks final values and identities for the supplied data. Its assertions do not directly check the intermediate `confirmed` state or the Order 2 status before tuple mutation. The review trace checked those transitions separately. The backup is an in-memory snapshot and the payment step simulates an alias within one process. No practical score was assigned.

## Lesson 2 memory management practice

Exercises 04 and 05 are complete in guided mode. The learner wrote the implementations with guidance. ChatGPT authored both test suites. [Lesson 2 assessment](../../assessments/phase-01-python-foundations/lesson-02-memory-management-assessment.md)

### Exercise 04 — Memory Management

[Implementation](exercise-04-memory-management/main.py) · [Tests](exercise-04-memory-management/test_main.py)

| Scenario | Source assertions | Runtime assertions passed |
| --- | ---: | ---: |
| A — Reference counting | 1 | 1 |
| B — List capacity | 5 | 5 |
| C — Circular references | 2 | 2 |
| D — Traced allocations | 8 | 11 |
| **Total** | **16** | **19** |

The memory-output helper's assertion executes four times. The direct run reported reference counts `4, 3, 2`. Shallow list sizes grew in steps of 88, 120, and 184 bytes. Manual collections reported 0, then 2 objects. Current traced memory fell from 21.35 MiB to 0.02 MiB after clearing, while the displayed peak stayed at 21.35 MiB. These are observations for the reviewed run. The suite checks parsed program output, including a relative memory decrease. It has no separate expected-exception checks.

**Review.** No blocking defect in the four scenarios. Exact reference and collection counts are observations for the isolated CPython setup. The comment at `main.py:48` explains why the pair remains reachable. A global collection may also find unrelated unreachable objects in a larger process. As an optional improvement for reusable code, restore the previous collector state and stop tracing in `finally` blocks (`main.py:37–54` and `main.py:61–83`).

### Exercise 05 — Backend Memory Management

[Implementation](exercise-05-backend-memory-management/main.py) · [Tests](exercise-05-backend-memory-management/test_main.py)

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

**Scenario B.** After 100,000 customer accesses, the cache contained 1,000 keys, from 99000 through 99999. A duplicate access returned the same dictionary and kept key order. Inserting 100000 evicted 99000, leaving 99001 as the oldest. FIFO follows insertion order. LRU follows access recency. Updating the value for an existing built-in dictionary key leaves its insertion position unchanged.

**Scenario C.** The direct trace observed records generated one at a time and both the cache and batch peaked at 1,000 entries. The record and batch counters were updated before each of the 100 standard batch clears.

| Records | Batches observed |
| ---: | ---: |
| 100,000 | 100 |
| 100,500 | 101 |
| 500 | 1 |
| 0 | 0 |

The default case runs the actual script. The edge cases split the source at its Scenario C heading, substitute the record count in memory, and execute that section in a fresh namespace. This exercises the learner's loop and checks the emitted group sizes and final state. It depends on the exact heading and assignment text (`test_main.py:137–171`) and does not exercise a callable import API or interactions with the rest of `main.py`. Insertion is a print simulation. The suite offers no evidence about PostgreSQL, real transactions, concurrent calls, or production memory.

**Review.** No blocking defect in the demonstrated cases. The reachable history is intentionally unbounded for the leak demonstration. For reusable code, accept a record iterator, batch limit, and insertion callback so edge cases can exercise an ordinary interface. Consider cache weight and mutability if adapting the cache for production. The suite has no separate expected-exception checks.

### Verification — 2026-12-03

From the repository root, ran both `main.py` demonstrations and both `test_main.py` suites using `.venv/bin/python -E -B`. All supplied test groups passed on CPython 3.14.9. An inline audit with `.venv/bin/python -E -B -` counted the `assert` nodes and recorded each evaluation without changing the files. Optimization was off, and all 64 evaluations passed with zero failures or skips. A separate runtime trace verified the default cache and batch bounds. Both exercises remain guided and unscored.
