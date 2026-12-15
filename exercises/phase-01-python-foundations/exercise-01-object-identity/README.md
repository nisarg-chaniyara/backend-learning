# Exercise 01 — Object Identity and References

[Lesson 01 — Python Execution Model and Object Fundamentals](../../../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md) · Completed in guided mode

## Objective

Compare what objects contain with whether two names point to the same object. Explain why this matters when a backend receives two requests with the same data.

## Requirements and expected results

Scenario E's instructions survive in [main.py](main.py#L85). The other scenarios below document the behavior shown by the implementation and tests. Scenarios F–J were added with guidance.

| Scenario | Input or relationship to model | Expected equality (`==`) | Expected identity (`is`) |
| --- | --- | --- | --- |
| A | Separate lists `list1` and `list2`, both containing `[10, 20, 30]` | True | False |
| B | `list_a` and `list_b` point to one list containing `[10, 20, 30]` | True | True |
| C | Names `a` and `b` both bound to the integer literal `5` | True | True on the reviewed CPython runtime |
| D | Names `x` and `y` each take the result of a separate `int("1000")` call | True | False on the reviewed CPython runtime |
| E | `request_1` vs. `request_2`, two distinct dictionaries with the data below | True | False |
| E | `request_1` vs. `request_3`, two names for the first dictionary | True | True |
| E | `request_2` vs. `request_3` | True | False |

For Scenario E, use this data for each independent request. Explain why equal request content can belong to different dictionary objects.

```python
{"user_id": 101, "name": "John", "role": "customer"}
```

For A–D, compare the values returned by `id()` within the same run. The relationship should match the identity column. The specific numbers can change between runs. The integer observations are specific to CPython and do not define how to compare integer values in an application.

## Additional cases covered

| Case | Example | Expected result |
| --- | --- | --- |
| F | Two separate empty lists | Equal, different identities |
| G | Two separate empty dictionaries | Equal, different identities |
| H | `1` and `True` | Equal, different identities and types (`int` and `bool`) |
| I | `10` and `10.0` | Equal, different identities and types (`int` and `float`) |
| J | Two names bound to `None` | Equal, same identity |

## Completion criteria

Show the equality and identity comparisons. Explain which names share an object and why a numeric identity result from one runtime is insufficient for value comparison. Run the supplied checks.

## Source and limits

The [implementation](main.py), [checks](test_main.py), and [learning log](../../../DAILY_LOG.md#2026-12-01--lesson-1-exercise-01-review) establish the reviewed examples and which work was guided. The full original prompt, any exact output layout, and any additional requirements for A–D were not recovered.

## Run the exercise

From the repository root, use the existing virtual environment.

```sh
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-01-object-identity/main.py
```

## Run the automated tests

```sh
.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-01-object-identity/test_main.py
```

## Historical review — 2026-12-01

The learner implemented core scenarios A–E independently and corrected Scenario D using string-to-integer conversion after ChatGPT explained integer constant reuse. ChatGPT supplied the remaining conceptual comments, edge cases, and assertions.

**Verification.** From the repository root, ran `.venv/bin/python -E -B exercises/phase-01-python-foundations/exercise-01-object-identity/main.py` and the same command with `test_main.py`. Both exited successfully on CPython 3.14.9. An inline verification run using `.venv/bin/python -E -B -` counted 26 `assert` statements in the syntax tree and traced each once with optimization disabled. All ten scenarios ran as expected. There were zero assertion failures or skips. The import in the test script ran the demonstration, and the printed IDs differed across the two processes in this check.

**Findings.** The comparisons are correct for the stated scope. The initial success banner at `test_main.py:51` reported 24. A change outside this review updated it to 26, and a direct rerun and repeat trace confirmed the updated result. Scenario C's two equal literals at `main.py:49` and `:50` demonstrate shared identity on this runtime. That example alone cannot isolate the small-integer cache from compiler reuse of constants. The CPython identity observations in C and D have only been checked on this version.

**Optional improvements.** A script entry point can keep demonstration output quiet on import when the module becomes reusable. Direct checks for the concrete types printed in H and I would extend the test suite beyond equality and identity. The existing tests cover those comparisons in all ten scenarios. Completion is recorded as partially independent guided practice. At that review, independent test authorship and practical assessment were still pending.
