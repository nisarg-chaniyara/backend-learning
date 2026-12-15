# Exercise 02 — Object Manipulation

[Lesson 01 — Python Execution Model and Object Fundamentals](../../../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md) · Completed in guided mode

## Objective

Predict what happens when Python names or container entries point to the same object. Show the effect of changing the object, replacing a reference, and copying nested data.

## Input and requirements

These scenarios are reconstructed from the script, tests, and prior review.

| Scenario | Starting data | Behavior to demonstrate |
| --- | --- | --- |
| A — Mutation and reassignment | `original` contains `[10, 20]`. `reference` first points to that list. | Add `30` through the shared reference. Then bind `reference` to a separate `[100, 200]` list and add `300`. |
| B — Shallow and deep copies | Use the `original_user` record below. | Make a shallow copy and a deep copy of the same starting record. In `shallow_user`, change the name to David, add Django, and change the city to Mumbai. In `deep_user`, add FastAPI and change the city to Pune. |
| C — Augmented assignment | `list_a` and `list_b` both point to `[10, 20]`. | Extend `list_a` with `[30]` using `+=`. Then use ordinary concatenation with `[40]` and assign the result to `list_a`. |
| D — Tuple item assignment | `items` contains `[10, 20]`. The only entry of `container` is a reference to `items`. | Append `30` through the tuple. Try replacing its only entry with `[100]`, then try `+= [40]` on that entry. Observe the error and the list state after each attempt. |
| E — Shared references in a deep copy | `original_developers` maps both `developer_1` and `developer_2` to `shared_skills`, which contains `["Python"]`. | Copy the dictionary deeply. Add Django through one key in `cloned_developers`. Compare the lists reached by both keys in each dictionary. |

```python
original_user = {
    "name": "John",
    "skills": ["Python", "Flutter"],
    "address": {
        "city": "Ahmedabad"
    }
}
```

## Expected results

- A. Both names first see `[10, 20, 30]`. After reassignment, `original` keeps that list and `reference` sees `[100, 200, 300]`.
- B. The original keeps John and the shallow copy shows David. Both see the same skills `["Python", "Flutter", "Django"]` and city Mumbai. The deep copy keeps John and independently shows `["Python", "Flutter", "FastAPI"]` and Pune.
- C. After `+=`, both names see the same `[10, 20, 30]` list. After concatenation and reassignment, only `list_a` sees `[10, 20, 30, 40]`.
- D. The direct slot assignment raises `TypeError` and leaves `items` as `[10, 20, 30]`. The augmented slot assignment also raises `TypeError`, but the list is already `[10, 20, 30, 40]`. The tuple still holds the original list.
- E. Both original keys see `["Python"]`. Both copied keys see the same copied list `["Python", "Django"]`. The original and copied lists are distinct objects.

## Completion criteria

Demonstrate all five results and explain which objects still share a reference after each operation. Compare both values and identities. Run the supplied checks.

## Source and limits

The [implementation](main.py), [checks](test_main.py), [lesson notes](../../../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#shallow-and-deep-copies), and earlier review support this reconstruction. The original prompt, wording of the separate prediction exercise, and any additional restrictions were not recovered.

## Run the exercise

From the repository root, use the existing virtual environment.

```sh
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-02-object-manipulation/main.py
```

## Run the automated tests

```sh
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-02-object-manipulation/test_main.py
```

## Historical review — 2026-12-01

The learner implemented all five scenarios and correctly predicted all three outputs in a separate nested dictionary reference-replacement exercise, as reported by the learner. ChatGPT reviewed the implementation, clarified nested dictionary mutation, revised explanatory comments, and wrote the tests at the learner's request. The learner chose to keep assertions in the test script and leave exception-tracking flags out of the demonstration. The initial tests failed with `AttributeError` because they expected flags absent from `main.py`. The revised tests inspect final objects and use fresh objects for intermediate states and expected exceptions.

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

At that review, the independent practical assessment was planned for Exercise 03. Independent test authorship and the practical result were still pending.
