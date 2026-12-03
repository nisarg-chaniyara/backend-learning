# Lesson 2 assessment — Python Memory Management

The learner completed this work with ChatGPT across December 2–3, 2026. The conceptual and interview scores below are ChatGPT assessments supplied by the learner. Codex independently verified the practical scripts and documented examples.

## Conceptual assessment

| Section | Score |
| --- | ---: |
| A | 29/30 |
| B | 37/40 |
| C | 28/30 |
| **Total** | **94/100** |

Six answers were fully correct and four received partial credit. None was completely incorrect.

| Question | Topic | Score |
| --- | --- | ---: |
| 1 | Stack and heap memory | 9/10 |
| 2 | Object lifetime | 10/10 |
| 3 | Memory allocation | 10/10 |
| 4 | Reference counting | 10/10 |
| 5 | Mutation vs reassignment | 10/10 |
| 6 | Circular references | 7/10 |
| 7 | Generational garbage collection | 10/10 |
| 8 | Memory leaks | 9/10 |
| 9 | Memory profiling | 10/10 |
| 10 | Production memory management | 9/10 |

### Learning corrections

- Python frames describe interpreter execution state. Their storage need not correspond to native machine stack frames.
- Object deallocation can leave freed pages available for allocator reuse. Immediate release to the operating system is not guaranteed.
- `gc.collect()` returns the sum of collected and uncollectable objects found. A pair of mutually referencing lists is one cycle involving two objects. Each list can retain one strong reference after the external names are gone.
- Reachable data the application no longer needs can cause a logical memory leak.
- Resident set size (RSS) and traced Python allocations measure different things. RSS can include shared resident pages, and extensions may allocate outside tracing.
- Choose a cache limit based on memory consumption as well as entry count.
- Stream large input and process bounded batches. Use reliable transactions, checkpoints, and retry semantics for real imports.

These corrections record discussion and assessment feedback. They do not add a new independent score.

## Practical verification

Both exercises were guided. ChatGPT authored both suites at the learner's request. Codex ran the unchanged files with assertions enabled on CPython 3.14.9 and counted actual evaluations.

| Exercise | Source assertions | Runtime assertions passed | Expected-exception checks |
| --- | ---: | ---: | ---: |
| 04 — Memory Management | 16 | 19 | 0 |
| 05 — Backend Memory Management | 33 | 45 | 0 |
| **Total** | **49** | **64** | **0** |

The tests verify local demonstration behavior, including simulated batch insertion. No independent practical score was assigned. [Exercise results and limitations](../../exercises/phase-01-python-foundations/README.md#lesson-2-memory-management-practice)

## Interview preparation

All eight topics were completed. The first attempt was **77.5/80 (96.875%)**. The revised result was **79/80 (98.75%)**. The reference-counting prediction was corrected from `3, 2, 2` to `4, 3, 2`. [Topic scores and interview answers](../../interview-preparation/phase-01-python-foundations/lesson-02-interview-preparation.md)
