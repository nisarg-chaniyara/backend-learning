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

## Lesson 3 assessment

The [Lesson 3 assessment record](lesson-03-language-fundamentals-assessment.md) documents the consolidated theory pass **45.25/50 (90.5%)**, the interview pass **94.5/100**, and links to independently verified practical evidence. The practical average was **99.43/100**.

## Exercise 06 — User Data Processing and Validation

The learner completed the implementation and revised it after ChatGPT code review. ChatGPT provided the tests and assigned the following **revised implementation score after review and corrections**. Codex verified the behavior within the mentor-approved scope. [Exercise verification and limitations](../../exercises/phase-01-python-foundations/exercise-06-user-data-processing/README.md#verified-results-and-completion)

| Evaluation area | Score |
| --- | ---: |
| Normalization | 15/15 |
| Validation | 20/20 |
| Duplicate detection | 15/15 |
| Categorization | 10/10 |
| Comprehensions and lookup | 10/10 |
| Summary generation | 10/10 |
| Edge-case handling | 10/10 |
| Complexity assessment | 4.1/5 |
| Readability and input preservation | 5/5 |
| **Revised total** | **99.1/100** |

Independent verification confirmed **12 test groups and 111 checks passed with zero failures**. All 29 original edge cases also passed in separate probes. This record is for Exercise 06.

## Exercise 07 — E-commerce Order and Invoice Processing

ChatGPT awarded the learner **99.40/100** as a revised assessment after feedback. The learner wrote the implementation and independently corrected the shared-list defect found by Codex. ChatGPT provided guidance and authored the test suite. Codex independently verified the corrected implementation. [Exercise verification and limitations](../../exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/README.md#verified-results-and-completion)

| Evaluation area | Score |
| --- | ---: |
| Implementation tasks 1–7 | 90/90 |
| Edge cases | 5/5 |
| Time complexity | 0.75/1 |
| Space complexity | 0.90/1 |
| Worst-case complexity | 0.75/1 |
| Readability and input preservation | 2/2 |
| **Revised total** | **99.40/100** |

The complexity subtotal was **2.40/3**. The learner corrected three initial gaps with mentor feedback. Nested loops here visit the items in each order, and slice cost depends on page size. The normalized item lists occupy space. The worst-case cost of each catalogue lookup is multiplied by the number of lookups.

On 2026-12-11, Codex verified **370 mentor checks in 14 groups** and **212 independent checks**, all passed. Three additional mutation probes passed. The in-memory negative control produced 367 passes and three expected failures. The current mentor suites for Exercises 06 and 07 account for **481 passing checks** across their recorded runs, 111 and 370 respectively. The original 356-check Exercise 07 suite is historical evidence.

## Exercise 08 — Role-Based Permissions and API Event Processing

The learner wrote the seven tasks with mentor guidance. ChatGPT awarded **99.8/100** after feedback and supplied the original suite. Codex independently verified the implementation and retained the mentor's score. [Exercise verification and review](../../exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md#verified-results-and-completion)

| Evaluation area | Score |
| --- | ---: |
| Implementation tasks 1–7 | 90/90 |
| Edge cases | 5/5 |
| Average time complexity | 0.95/1 |
| Additional space complexity | 0.90/1 |
| Backend performance comparison | 0.95/1 |
| Readability and input preservation | 2/2 |
| **Revised total** | **99.8/100** |

The mentor deducted 0.05 for the initial pagination bound, 0.10 for the initial explanation of cumulative effective permission storage, and 0.05 for describing separate collision chaining where CPython uses probing. The learner corrected the time and space explanations. The complexity subtotal is **2.80/3**.

On 2026-12-14, Codex reproduced **963/963** mentor checks and verified **991/991** after test improvements, both in 11 groups on CPython 3.14.9. The independent audit passed **382/382** checks. The revised suite detected all **20** selected in-memory mutations, including six the original suite missed.

### Lesson 3 practical exercise totals

| Exercise | Final score | Verified mentor checks before this review | Current permanent checks |
| --- | ---: | ---: | ---: |
| 06 | 99.1/100 | 111/111 | 111/111 |
| 07 | 99.40/100 | 370/370 | 370/370 |
| 08 | 99.8/100 | 963/963 | 991/991 |
| **Average score and total checks** | **99.43/100** | **1,444/1,444** | **1,472/1,472** |

The totals count permanent suites across their recorded runs. Independent probes and mutation runs are recorded separately. [Consolidated Lesson 3 assessment](lesson-03-language-fundamentals-assessment.md)
