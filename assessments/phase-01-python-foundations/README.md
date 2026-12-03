# Phase 1 practical assessments

Lesson 1 [conceptual coverage and introductory assessment](../../PROGRESS.md) are recorded with a learner-reported score of 93/100. Exercise 03 provides practical implementation evidence with feedback and assisted verification.

## Lesson 1 practical assessment requirements

After [practice](../../exercises/phase-01-python-foundations/README.md), predict the output of a fresh example before running it. Diagnose a nested mutable state bug, implement and test an appropriate fix, and explain what was shared before and after the fix. Include evidence for equality versus identity and mutation versus rebinding. Explain a copy strategy for a fictional backend record and how a regression test would catch leaked state.

Evaluate explanation, correctness, independence, debugging, edge-case awareness, and code quality against the actual attempt. Store future evidence here using the [practical assessment template](../../resources/templates/practical-assessment.md).

## Exercise 03 — Backend Order Management

The learner authored all five business tasks and corrected the copy, total storage, and backup mistakes after conceptual feedback. The implementation demonstrated independent order objects and a historical copy, intentional payment aliasing, and tuple item assignment behavior. The included suite and separate review audit passed. Test authorship was assisted and independent test writing is deferred. The reviewed result covers the supplied exercise and does not establish completion of every Lesson 1 assessment criterion. No practical score was assigned. [Exercise 03 review](../../exercises/phase-01-python-foundations/README.md#exercise-03-review--2026-12-01)

## Lesson 1 completion evidence

Completion was recorded on 2026-12-02. The conceptual assessment score was 93/100. The learner reported completing all eight interview topics. The interview guide records corrections discussed during preparation. No independent reassessment of those corrections or aggregate interview score was recorded. [Interview guide](../../interview-preparation/phase-01-python-foundations/lesson-01-interview-preparation.md)

| Exercise | Mode | Runtime assertions passed | Additional expected-exception checks passed |
| --- | --- | ---: | ---: |
| 01 — Object Identity and References | Guided | 26 | 0 |
| 02 — Object Manipulation | Guided | 42 | 2 |
| 03 — Backend Order Management | Learner implementation with feedback and assisted tests | 56 | 1 |
| Total | | 124 | 3 |

On CPython 3.14.9, an inline verifier launched each `test_main.py` with `.venv/bin/python -E -B` and counted evaluations using an in-memory syntax-tree audit with assertions enabled. There were zero failures and skips. The totals count runtime evaluations, including repeated assertions inside loops. Independent test writing is deferred to the testing lessons. The practical evidence is unscored. [Exercise reviews](../../exercises/phase-01-python-foundations/README.md)

## Lesson 2 assessment

The [Lesson 2 assessment record](lesson-02-memory-management-assessment.md) contains the ChatGPT-assessed conceptual and interview results and the verified guided exercise counts.
