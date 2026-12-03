# Learning progress

## Phase 1 — Python Foundations

**Status.** In progress.

**Completed lesson.** Lesson 1 — [Python Execution Model and Object Fundamentals](notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md). Completion recorded on 2026-12-02.

| Evidence area | Status |
| --- | --- |
| Conceptual coverage | Covered at introductory level. The learner studied source and bytecode, CPython execution, the interpreter and virtual machine, dynamic and strong typing, names and object references, mutability, equality, identity, shared references, shallow and deep copying, rebinding, and nested mutation. |
| Introductory conceptual assessment | Completed with a learner-reported score of 93/100. The learner correctly explained shallow and deep copying, reassignment, mutation through shared references, and the distinction between equality and identity after initial difficulty. |
| Guided practice | Exercises 01 and 02 are complete in guided mode. For Exercise 02, the learner implemented all five scenarios and correctly predicted all three outputs in a separate nested dictionary example. ChatGPT provided conceptual guidance, comment revisions, and the tests. All 42 assertions and both expected-exception checks passed on CPython 3.14.9. See the [exercise reviews](exercises/phase-01-python-foundations/README.md). |
| Practical coding | Exercise 03 — Backend Order Management is complete. The learner implemented all five tasks, addressed feedback on copying, stored totals, and backup isolation, and used generator expressions independently before formal coverage. |
| Lesson notes and examples | Finalized. All 16 lesson examples and 8 interview examples matched their displayed output on CPython 3.14.9. |
| Automated testing | Guided and assisted exercises passed 124 runtime assertions (26, 42, and 56) and 3 additional expected-exception checks (0, 2, and 1). Independent test writing is deferred to dedicated testing lessons. |
| Practical assessment | Exercise 03 provides reviewed learner implementation with feedback and ChatGPT-authored tests. The [assessment record](assessments/phase-01-python-foundations/README.md) gives the scope of the evidence. The practical result is unscored. |
| Interview preparation | All eight topics completed, as reported by the learner. The [interview guide](interview-preparation/phase-01-python-foundations/lesson-01-interview-preparation.md) records the corrected misconceptions. No aggregate score was recorded. |
| Mastery | Interview corrections are documented. Independent reassessment of those corrections is unrecorded. |
| Projects | No completed backend projects in this repository. |

Supplemental notes support revision. Exercise 03 records learner-authored implementation and feedback-driven corrections. Factory functions were previewed. Formal coverage of generator expressions and independent test writing remain ahead.

**Completed lesson.** Lesson 2 — [Python Memory Management](notes/phase-01-python-foundations/lesson-02-python-memory-management.md). The learner completed the work across 2026-12-02 and 2026-12-03. Completion was recorded after verification on 2026-12-03.

| Evidence area | Status |
| --- | --- |
| Conceptual assessment | ChatGPT assessed the learner at **94/100**. Sections A, B, and C were 29/30, 37/40, and 28/30. [Question scores and corrections](assessments/phase-01-python-foundations/lesson-02-memory-management-assessment.md) |
| Guided practical work | Exercises 04 and 05 passed with **19 and 45 runtime assertions**, respectively. There were no expected-exception checks. ChatGPT authored both suites. The exercises remain unscored, and independent test writing is deferred. [Exercise verification](exercises/phase-01-python-foundations/README.md#lesson-2-memory-management-practice) |
| Interview preparation | Eight topics completed with ChatGPT. First attempt **77.5/80 (96.875%)**, revised **79/80 (98.75%)**. [Interview guide](interview-preparation/phase-01-python-foundations/lesson-02-interview-preparation.md) |
| Documentation and runtime | The completion edition had 19 verified Python examples. After the documentation pass, all 18 current examples passed on CPython 3.14.9. Version-specific collector behavior was checked against the tagged official documentation and the local runtime. |
| Deferred work | Advanced collector algorithms, threshold tuning, promotion experiments, and independent test writing. The database exercise simulated insertion. |

**Next lesson.** Phase 1, Lesson 3 — Python Language Fundamentals, starting with numeric data types in the [roadmap](ROADMAP.md#python-language-fundamentals). Status: not started.

## Supporting skills and Git setup

Workspace initialization and Git setup are complete. Git and GitHub remain supporting skills to revisit when a practical task calls for them.

| Area | Evidence or status |
| --- | --- |
| Repository | The learner verified the repository root and the `main` branch. |
| Identity and credentials | The learner verified the effective personal Git author identity, the personal GitHub credential username, and repository-specific HTTP credential matching (`credential.useHttpPath` is true). |
| Remote | The learner successfully configured and verified the personal GitHub fetch and push remote. The learner previously confirmed read access. |
| Hygiene | The learner manually created and reviewed `.gitignore`, verified that `.venv/` and all existing `.DS_Store` files are ignored, and added or verified rules for `.sqlite3`, `.sqlite3-journal`, `.sqlite3-wal`, and `.sqlite3-shm`. |
| Staged review | The staged filenames matched the intended 22-file inventory. The staged whitespace check passed. |
| Sensitive-content review | Codex inspected all 22 files using filesystem reads and found no staging blockers. |
| Initial root commit | `cad4960` with message `chore: initialize backend learning workspace`. The commit contains 22 files and 1,703 insertions. |
| First push and upstream | The first push succeeded, verifying remote write access. Local `main` tracks `origin/main`. |
| Initial post-push checkpoint | The learner reported a clean working tree after the first push. At that checkpoint, local `HEAD` and `origin/main` both referenced `cad4960`. |
| Lesson 1 Git milestone | The learner reported committing `9c07dd3` on `main` with message `feat(python): complete lesson 01 execution and object fundamentals`. The commit changed 15 files with 1,748 insertions and 70 deletions. The push to `origin/main` succeeded, and the working tree was clean at that reported checkpoint. |

The learner performed the Git checks. These entries reflect historical checkpoints. [DAILY_LOG.md](DAILY_LOG.md)
