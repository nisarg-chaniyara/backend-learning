# Lesson 3 assessment — Python Language Fundamentals

The learner completed the consolidated theory assessment with the ChatGPT mentor and passed. The score and correction topics below are supported by the learner's completion brief. Local verification checked the arithmetic and revision examples. No reassessment is required.

## Consolidated theory assessment

| Question | Score |
| --- | ---: |
| Q1 | 4/5 |
| Q2 | 5/5 |
| Q3 | 5/5 |
| Q4 | 4.5/5 |
| Q5 | 4.5/5 |
| Q6 | 3.75/5 |
| Q7 | 3.5/5 |
| Q8 | 5/5 |
| Q9 | 5/5 |
| Q10 | 5/5 |
| **Total** | **45.25/50 (90.5%)** |

The score table is complete. The full ten question texts, the learner's verbatim answers, and the per-question mapping from deductions to corrections were unavailable. The recorded examples and correction themes below keep their original evidence. They are not assigned to question numbers without a source.

| Revision area | Preserved evidence and correct reasoning |
| --- | --- |
| Negative floor division and modulo | The learner had incorrect predictions, but the original operands and answers are unavailable. Floor division rounds toward negative infinity. With a nonzero divisor, multiplying the floor quotient by the divisor and adding the remainder returns the integer dividend. [Revision trace](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#2-arithmetic-operators-and-precedence) |
| String transformation | The learner hardcoded the John-to-Rohn result. Preserve the original suffix with the supplied expression `name = "R" + name[1:]`. [String examples](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#8-strings-and-immutability) |
| Slice and copy behavior | List slicing builds a new outer container and reuses nested references. The deeper mutable objects can still change through another reference. [List and copy examples](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#10-lists) |
| Numeric equality and hashing | Equal numeric values such as `1`, `True` and `1.0` address one dictionary key. Their types differ. A collision between unequal values does not merge them. [Original numeric keys](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#14-hashability-hashing-and-equality) |
| Tuple hashability and frozenset ordering | Tuple elements must all be hashable. A mutable list inside a tuple prevents hashing. A frozenset is immutable and unordered. [Tuples and sets](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#11-tuples) |
| Comprehension | The mentor recovered the learner's original expression. It processes every number, doubles the key with `number * 2`, and uses `(number + 1) * 2` as the value. The correction filters even numbers and maps each original number to its square. The exact assessment input is still unavailable. [Original and corrected expressions](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#16-comprehensions) |
| Structural pattern matching | The brief identifies this topic and asks to preserve its question if available. The question and learner answer are unavailable. [Supplementary revision example](../../notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#18-structural-pattern-matching) |

## Practical evidence

The existing [phase assessment index](README.md#lesson-3-practical-exercise-totals) is the source for the independently verified practical scores. Average **99.43/100** is the rounded arithmetic mean of 99.1, 99.4 and 99.8. The **1,472/1,472** checks count the current permanent suites for Exercises 06–08. Original suite counts, independent probes and negative controls are recorded separately. These are historical exercise results.

| Exercise | Final score | Permanent checks | Revision evidence |
| --- | ---: | ---: | --- |
| 06 | 99.1/100 | 111/111 | Registration data, strict validation, ordered email deduplication, priority, categorization, lookup and summary. [Exercise 06 review and input limitations](../../exercises/phase-01-python-foundations/exercise-06-user-data-processing/README.md#verified-results-and-completion) |
| 07 | 99.4/100 | 370/370 | Decimal calculations, line-level rounding, invoices and pagination. Code review verified the corrected shared-list design with a regression and negative control. The README also records the Decimal context limit. [Exercise 07 review](../../exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/README.md#verified-results-and-completion) |
| 08 | 99.8/100 | 991/991 | Normalization, role union and indexing, authorization priority, audit order, summary, filters and pagination. Historical evidence includes 963/963 original checks, 382/382 independent checks in 13 scenarios, and 20/20 selected mutations detected. [Exercise 08 review](../../exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md#verified-results-and-completion) |

The verified Exercise 07 dataset contained 8 orders, 4 accepted invoices and 29 units. Subtotal was 11594.39, discounts were 1369.94, taxable value was 10224.45, GST was 1776.50 and total payable was 12000.95. [Invoice and summary tables](../../exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/README.md#verified-expected-results)

The verified Exercise 08 dataset contained 8 users, 7 active and 1 inactive, and 24 requests, 7 allowed and 17 denied. The configured filters returned 7 requests across 4 pages. [Audit and pagination tables](../../exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md#verified-expected-outputs)

## Interview preparation

The learner passed all ten topics with a mentor score of **94.5/100 (94.5%)**. The interview record holds the scores, supplied examples, learner corrections and missing evidence. The mentor inspected the final secure-update solution. The new documentation checks are recorded separately. [Lesson 3 interview preparation](../../interview-preparation/phase-01-python-foundations/lesson-03-interview-preparation.md)

Learning, practical exercises, assessments, interview preparation, and documentation are complete with final mentor approval. No additional reassessment or documentation corrections are required.
