# Exercise 04 — Memory Management

[Lesson 02 — Python Memory Management](../../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md) · Completed in guided mode

## Objective

Use small experiments to see how references keep objects alive, how list storage grows, and how Python memory tracing changes after a list is cleared.

## Experiments and expected results

Use a fresh process for the program. The following scenarios are reconstructed from the implementation, checks, and lesson notes.

| Scenario | Input and task | Expected behavior in the reviewed setup |
| --- | --- | --- |
| A — Reference counting | Start with `a = [10, 20, 30]`, give `b` a reference to the list, and keep it in `c = {"data": a}`. Measure the count before deleting either name, after deleting `b`, and after deleting `a`. | `4, 3, 2` on the reviewed CPython 3.14.9 runtime. The temporary measurement reference contributes to the count. |
| B — List storage | Append 1 through 10 to `numbers`, an empty list, and show length and shallow size after each append. | The size grows in steps. Some appends fit in the existing storage. |
| C — Circular references | Create two lists that refer to each other. With automatic cycle collection off for the experiment, collect once while one external name still exists, and again after deleting that name. | The isolated example reports `First collection: 0` and `Second collection: 2`. These are object counts. |
| D — Traced memory | Put 100,000 dictionaries such as `{"id": 0, "name": "John"}` in `data`. Compare current and peak traced memory before and after clearing it. | Current traced memory falls and the peak does not decrease without a reset. |

## Technical constraints and checks

This exercise uses standard-library tools `sys`, `gc`, and `tracemalloc`. Absolute byte readings and exact reference counts depend on the runtime. The supplied checks read formatted output and require the final current reading to be below one tenth of the initial reading. They do not measure process resident memory.

## Completion criteria

Show all four experiments. Explain why the last external reference matters to cyclic collection, why consecutive appends can have the same measured size, and what the peak represents after the list is cleared. Run the supplied checks.

## Source and limits

The [implementation](main.py), [checks](test_main.py), [memory management notes](../../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md), and [assessment record](../../../assessments/phase-01-python-foundations/lesson-02-memory-management-assessment.md) support the scenarios and guided status. The verbatim prompt, any required output wording beyond the current test format, and any numeric thresholds in the original assignment were not recovered.

## Run the exercise

From the repository root, use the existing virtual environment.

```sh
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-04-memory-management/main.py
```

## Run the automated tests

```sh
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-04-memory-management/test_main.py
```

## Historical review — 2026-12-03

| Scenario | Source assertions | Runtime assertions passed |
| --- | ---: | ---: |
| A — Reference counting | 1 | 1 |
| B — List capacity | 5 | 5 |
| C — Circular references | 2 | 2 |
| D — Traced allocations | 8 | 11 |
| **Total** | **16** | **19** |

The memory-output helper's assertion executes four times. The direct run reported reference counts `4, 3, 2`. Shallow list sizes grew in steps of 88, 120, and 184 bytes. Manual collections reported 0, then 2 objects. Current traced memory fell from 21.35 MiB to 0.02 MiB after clearing, while the displayed peak stayed at 21.35 MiB. These are observations for the reviewed run. The suite checks parsed program output, including a relative memory decrease. It has no separate expected-exception checks.

**Review.** No blocking defect in the four scenarios. Exact reference and collection counts are observations for the isolated CPython setup. The comment at `main.py:48` explains why the pair remains reachable. A global collection may also find unrelated unreachable objects in a larger process. As an optional improvement for reusable code, restore the previous collector state and stop tracing in `finally` blocks (`main.py:37–54` and `main.py:61–83`).
