# Phase 1 exercise index

Use the [exercise template](../../resources/templates/independent-exercise.md) when preparing a new assignment. For independent practice, keep your implementation, observed results, and explanation of relevant edge cases. Add tests at the agreed stage. See the [practical assessment requirements](../../assessments/phase-01-python-foundations/README.md).

| Exercise | Lesson | What you practice | Status |
| --- | --- | --- | --- |
| [01 — Object Identity and References](exercise-01-object-identity/README.md) | 01 | Equality, identity, and shared references | Completed in guided mode |
| [02 — Object Manipulation](exercise-02-object-manipulation/README.md) | 01 | Mutation, reassignment, tuples, shallow and deep copies, and memoization | Completed in guided mode |
| [03 — Backend Order Management](exercise-03-backend-order-management/README.md) | 01 | Order totals, independent snapshots, and intentionally shared references | Completed with learner implementation, feedback, and assisted tests |
| [04 — Memory Management](exercise-04-memory-management/README.md) | 02 | Reference counts, list capacity, cycles, and traced allocations | Completed in guided mode |
| [05 — Backend Memory Management](exercise-05-backend-memory-management/README.md) | 02 | Request retention, FIFO cache limits, and bounded batches | Completed in guided mode |
| [06 — User Data Processing and Validation](exercise-06-user-data-processing/README.md) | 03 | Normalization, validation, duplicate detection, and data structure selection | Completed after review. Revised score 99.1/100. |
| [07 — E-commerce Order and Invoice Processing](exercise-07-ecommerce-order-invoice-processing/README.md) | 03 | Tuple unpacking, order validation, Decimal rounding, invoice totals, and pagination | Completed after re-verification. Revised score 99.40/100. [Verification](exercise-07-ecommerce-order-invoice-processing/README.md#verified-results-and-completion) |
| [08 — Role-Based Permissions and API Event Processing](exercise-08-role-based-permissions-and-api-event-processing/README.md) | 03 | Dictionaries, set membership, authorization priority, audit records, and pagination | Completed after independent verification. Revised score 99.8/100. [Verification](exercise-08-role-based-permissions-and-api-event-processing/README.md#verified-results-and-completion) |

For background, see the notes on [Lesson 01](../../notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md), [Lesson 02](../../notes/phase-01-python-foundations/lesson-02-python-memory-management.md) and [Lesson 03](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md). Eight exercises are complete across the first three lessons, with guided, assisted and independent modes shown above. Exercises 06–08 are the three independent Lesson 03 exercises. [Practical totals](../../assessments/phase-01-python-foundations/README.md#lesson-3-practical-exercise-totals)

## Earlier review links

These headings preserve links from the learning records. The review details are in each exercise README.

### Exercise 01 review — 2026-12-01

[Exercise 01 review](exercise-01-object-identity/README.md#historical-review--2026-12-01)

### Exercise 02 review — 2026-12-01

[Exercise 02 review](exercise-02-object-manipulation/README.md#historical-review--2026-12-01)

### Exercise 03 review — 2026-12-01

[Exercise 03 review](exercise-03-backend-order-management/README.md#historical-review--2026-12-01)

## Lesson 2 memory management practice

The learner wrote both implementations with guidance. ChatGPT authored both test suites. [Lesson 2 assessment](../../assessments/phase-01-python-foundations/lesson-02-memory-management-assessment.md)

### Exercise 04 — Memory Management

[Exercise 04 review](exercise-04-memory-management/README.md#historical-review--2026-12-03)

### Exercise 05 — Backend Memory Management

[Exercise 05 review](exercise-05-backend-memory-management/README.md#historical-review--2026-12-03)

### Verification — 2026-12-03

From the repository root, ran both `main.py` demonstrations and both `test_main.py` suites using `.venv/bin/python -E -B`. All supplied test groups passed on CPython 3.14.9. An inline audit with `.venv/bin/python -E -B -` counted the `assert` nodes and recorded each evaluation without changing the files. Optimization was off, and all 64 evaluations passed with zero failures or skips. A separate runtime trace verified the default cache and batch bounds. Both exercises remain guided and unscored.
