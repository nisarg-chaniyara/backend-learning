# Daily learning log

## Historical progress — dates unrecorded

- Phase 1, Lesson 1. Studied Python execution and object behavior. Output-prediction questions focused on shared lists, nested copies, and reassignment versus mutation.
- Initially found shared references and nested shallow copies confusing. After additional explanations, correctly described outer-container copying, deep copying of supported nested objects, mutation through aliases, rebinding, and equality versus identity.
- Introductory conceptual assessment completed. Independent attempts, tests, and practical assessment await evidence.
- Historical development setup and Git checks are recorded in [PROGRESS.md](PROGRESS.md).

## 2026-11-30 — Workspace initialization

- Confirmed the workspace by path and filesystem contents. The existing virtual environment reported CPython 3.14.9, active virtual environment prefixes, and pip 26.2.2 using its explicit interpreter.
- Established the curriculum, repository instructions, documentation standards, Lesson 1 notes, learner records, and practice and assessment locations. This was setup work.
- The initial inspection inadvertently ran the read-only command `git status --short`. It returned no short-format entries at that point. That output is not a final verification of hygiene, staged changes, branch, remote, or permissions. Subsequent inspection used filesystem checks.
- Nine runnable lesson examples matched their documented output, and one tuple edge-case assertion passed. See the [lesson verification record](notes/phase-01-python-foundations/lesson-01-python-execution-and-object-fundamentals.md#verification). Learner tests and assessments remain pending.
- Next, review the workspace, perform manual Git hygiene and the first reviewed commit and push when ready, and complete Lesson 1 practice and assessment before starting Lesson 2.

## Pre-commit hygiene verification and review

- The learner manually verified the repository root, `main` branch, effective personal Git author identity, personal GitHub credential username, repository-specific HTTP credential matching, and personal GitHub fetch and push remote. The learner created and reviewed `.gitignore` and verified that `.venv/` and all existing `.DS_Store` files are ignored.
- The learner counted 22 intended untracked files, comprising 21 Markdown files and `.gitignore`, and used `git ls-files` to confirm the index was empty before staging.
- Codex used filesystem reads to review all 22 files for sensitive content, portability, learning status, and ignore rules. The review found no actual secrets or confidential company content and no staging blockers. Codex ran no Git commands during that review. The initial filename listing surfaced a filename under `.venv/`. No file there was opened.
- The learner approved targeted documentation corrections based on the review. At that point, manual staging, staged-diff review, the first commit, the first push, and remote write access verification were still pending.

## First commit, push, and final setup verification

- The learner manually added or verified the SQLite ignore rules for `.sqlite3`, `.sqlite3-journal`, `.sqlite3-wal`, and `.sqlite3-shm`. The learner staged the intended files, confirmed that the staged filenames matched the 22-file inventory, and verified that the staged whitespace check passed.
- The learner created root commit `cad4960` on `main` with the message `chore: initialize backend learning workspace`. The commit contains 22 files and 1,703 insertions.
- The learner pushed to the personal GitHub repository successfully, verifying remote write access. Local `main` tracks `origin/main`. At the post-push check, local `HEAD` and `origin/main` both referenced `cad4960`, and the working tree was clean.
- Git concepts reviewed through the workflow included ignore rules, the difference between working files and the staging index, checking staged content and whitespace before committing, root commits, remote write access, and upstream tracking.
- The learner performed all Git operations for this milestone. Codex recorded the supplied results and checked the updated records through filesystem reads. These documentation edits were made after the clean checkpoint and are uncommitted.

## 2026-12-01 — Lesson 1, Exercise 01 review

- The learner independently implemented core scenarios A–E and corrected Scenario D using runtime integer conversion after ChatGPT explained reuse of equal integer constants. ChatGPT supplied the remaining conceptual comments, edge cases, and assertions.
- Reviewed object IDs across processes, integer constant reuse and caching, string-to-integer conversion, numeric equality across types, the `None` singleton, assertions, and module import execution.
- Ran both learner scripts with the existing CPython 3.14.9 interpreter. All ten scenarios behaved as expected. An independent count and runtime trace confirmed 26 assertions passed with zero failures or skips. The initial banner said 24. After the banner changed to 26 outside Codex's edits, a direct rerun and repeat trace confirmed the result. Importing `main` ran its top-level demonstration. The printed object IDs differed across the two runs in this check.
- Recorded Exercise 01 as completed in guided mode. Recorded the learner-reported conceptual assessment score of 93/100 without assigning a practical score. See the [exercise review](exercises/phase-01-python-foundations/README.md).
- Exercise 02 is next. Exercise 03 is planned to assess independent practical coding ability. Learner-authored tests and the practical assessment remain pending. Lesson 2 has not started.

## 2026-12-01 — Lesson 1, Exercise 02 review

- The learner implemented all five scenarios and correctly predicted all three outputs in an additional nested dictionary reference-replacement example. ChatGPT clarified nested dictionary mutation, revised explanatory comments, and wrote the tests at the learner's request.
- The learner preferred keeping assertions in `test_main.py` and avoiding exception-tracking flags in `main.py`. The original tests looked for absent flags and raised `AttributeError`. ChatGPT revised the tests to inspect final objects and independently reproduce intermediate states and exception behavior. The learner reported that the revised script passed.
- Codex ran both scripts unchanged on CPython 3.14.9. Both exited successfully. The inline audit confirmed that assertions were enabled and all 42 passed, with 30 checking the demonstration objects and 12 checking fresh objects. Both separate expected-exception checks passed on fresh objects, and tracing confirmed both handled errors in `main.py`. See the [exercise review](exercises/phase-01-python-foundations/README.md#exercise-02-review--2026-12-01) for the coverage limits.
- Recorded guided completion for Exercise 02. The conceptual assessment remains 93/100. Exercise 03 is next and will serve as the independent practical assessment. Learner-authored tests and the practical result remain pending.

## 2026-12-01 — Lesson 1, Exercise 03 review

- The learner implemented all five order-management tasks. After feedback, they corrected shallow-copy sharing, stored the calculated amounts in the order dictionaries, and redirected edits from the backup to the live order. They reported that payment aliasing and tuple behavior were correct on the first attempt.
- Discussed fresh dictionaries, deep copies of a template, and factory functions as a preview. The learner independently used generator expressions with `sum()` before their formal coverage.
- ChatGPT authored the tests at the learner's request. The learner reported that all five groups passed. Codex reran both scripts on CPython 3.14.9 and audited 47 source assertions, 56 successful evaluations, and one separate expected-`TypeError` check. The final order amounts and statuses and the unchanged historical copy matched the supplied task scope.
- Recorded Exercise 03 as complete with learner implementation, feedback, and assisted verification. The conceptual score remains 93/100 and no practical score was assigned. Independent test writing is deferred to dedicated testing lessons. [Exercise review](exercises/phase-01-python-foundations/README.md#exercise-03-review--2026-12-01)

## 2026-12-02 — Lesson 1 completion

- Recorded completion of the conceptual assessment (93/100), two guided exercises, one assisted practical exercise, and all eight interview topics. The interview preparation result was reported by the learner. The practical and interview work remain unscored.
- Recorded the interview corrections on bytecode and the CPU, object types and mixed-type compatibility, integer identity, reuse of immutable objects, sharing within deep copies, and writes through shared nested dictionaries. Independent reassessment of these corrections is unrecorded. [Interview corrections](interview-preparation/phase-01-python-foundations/lesson-01-interview-preparation.md#corrections-from-interview-preparation)
- Re-ran the three exercise test scripts and audited their counts in memory. All 124 runtime assertions and 3 additional expected-exception checks passed on CPython 3.14.9. All 24 documented snippets also matched their displayed output. No exercise files were edited. [Assessment record](assessments/phase-01-python-foundations/README.md)
- Independent test writing remains deferred. Next is Phase 1, Lesson 2 — Python Memory Management. That lesson has not started.

## 2026-12-02 to 2026-12-03 — Lesson 2 learning and verification

- The learner reported completing Python memory management concepts, the conceptual assessment, guided Exercises 04 and 05, and eight interview topics with ChatGPT during these dates. ChatGPT assigned 94/100 for the conceptual assessment. Interview preparation moved from 77.5/80 to 79/80 after correction of the reference-counting prediction. [Assessment evidence](assessments/phase-01-python-foundations/lesson-02-memory-management-assessment.md)
- On December 3, Codex ran the unchanged demonstrations and suites with the existing CPython 3.14.9 interpreter. Exercises 04 and 05 passed 19 and 45 runtime assertions. No expected-exception checks were present. The backend demonstration retained 100,000 request objects until clearing, bounded the FIFO cache and batch at 1,000 entries, and handled the tested partial, small, and empty inputs. Database insertion was simulated. [Exercise review](exercises/phase-01-python-foundations/README.md#lesson-2-memory-management-practice)
- Verified 11 lesson examples and 8 interview examples locally. Checked the 3.14.5 garbage collection changes against the official tagged documentation after the learner approved read-only access. The local runtime confirmed generation 1. The optional `ps` probe was blocked by the sandbox and psutil was absent.
- Marked Lesson 2 complete. Advanced collector algorithms, threshold tuning, promotion experiments, and independent test writing remain deferred. Next is Phase 1, Lesson 3 — Python Language Fundamentals, starting with numeric data types. It has not started.

## 2026-12-03 — Documentation quality pass and Git continuity

- Recorded the learner's historical Lesson 1 Git milestone. Commit `9c07dd3` on `main` used the message `feat(python): complete lesson 01 execution and object fundamentals`. It changed 15 files, with 1,748 insertions and 70 deletions. The learner reported a successful push to `origin/main` and a clean working tree at that checkpoint. The initial commit record remains in place. The Git state was reported by the learner.
- Made very simple English, familiar learner examples, and clearly labeled evidence permanent documentation standards. Restored the Lesson 2 learning examples and added diagrams for memory behavior and backend workflows. The Lesson 1 pass focused on the tuple mutation diagram and its interview cross-reference.
- Re-ran all 18 current Lesson 2 Python examples, including 11 new or changed examples, on CPython 3.14.9. All matched their displayed output. The earlier completion record of 19 examples still applies to that edition. All 24 Lesson 1 snippets and both Lesson 2 exercise suites also passed.
- Lesson 2 remains complete and Lesson 3 remains unstarted. The guided practice classifications, assessment scores, and deferred work are preserved.

## 2026-12-10 — Exercise documentation convention

- Created individual READMEs for Exercises 01–05 using the existing scripts, checks, and learning records. The phase README now indexes the exercises and retains the earlier review anchors. Exercise 06 and its starter were unchanged.
- Updated the repository instructions, guide, and template to require a dedicated exercise README and to add tests at the agreed learning stage.
- Ran the existing Exercise 01–05 suites with `.venv/bin/python -E -B` on CPython 3.14.9. All five passed. The reconstructed prompts preserve the known examples and clearly identify gaps in the original wording. No assessment scores or completion statuses changed.

## 2026-12-10 — Lesson 3 and Git continuity update

- Recorded the ChatGPT-confirmed status of Lesson 3. All 19 theory topics and individual conceptual assessments are complete. Topic 19 scored 23/25 (92%). Lesson 3 remains in progress.
- Added the run command and completion criteria to Exercise 06. Independent implementation is pending. Tests will follow implementation and ChatGPT code review. Exercises 07 and 08 are planned, with full specifications pending. The final consolidated assessment, interview preparation, and complete lesson documentation remain pending.
- Recorded the learner-reported Lesson 2 commit `b6f8877` on `main`, with message `feat(python): complete lesson 02 memory management`. It changed 19 files with 1,607 insertions and 26 deletions. The push of `9c07dd3..b6f8877` succeeded. The learner reported a clean working tree and an up-to-date branch at that historical checkpoint.

## 2026-12-10 — Exercise 06 verification and completion

- The learner completed the seven tasks, review corrections, and complexity assessment. ChatGPT provided the automated tests and assigned a revised **99.1/100** after review. [Assessment](assessments/phase-01-python-foundations/README.md#exercise-06--user-data-processing-and-validation)
- The mentor clarified the input scope after implementation. Field lengths are bounded, age conversion stays within the interpreter's supported length, and values are JSON-compatible. The README records both out-of-scope errors and the harmless change in user 101's age formatting.
- Codex ran both scripts, independently counted 111 passing checks in 12 test groups, and reproduced all 29 documented edge cases. The input stayed unchanged and the accepted records and lookup reuse the normalized dictionaries. [Review details](exercises/phase-01-python-foundations/exercise-06-user-data-processing/README.md#verified-results-and-completion)
- Marked Exercise 06 complete. Lesson 3 remains in progress. Exercises 07 and 08, the consolidated assessment, interview preparation, and complete lesson documentation are pending.

## 2026-12-10 — Exercise 07 setup

- Created the [Exercise 07 specification and starter](exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/README.md) for independent implementation. The starter contains only the supplied data and task TODOs.
- Verified expected values for eight invoice lines, four invoices, summary totals, and two pages. The in-memory Decimal calculation agreed with a separate integer-paisa check. The expected payable total is 12000.95 including 1776.50 in GST.
- Exercise 07 implementation and tests remain pending. Exercise 08 is still planned. Lesson 3 remains in progress.

## 2026-12-11 — Exercise 07 review, correction, and completion

- The learner completed the seven tasks and revised the complexity answers with ChatGPT guidance. ChatGPT authored the suite and awarded a revised **99.40/100**. [Assessment](assessments/phase-01-python-foundations/README.md#exercise-07--e-commerce-order-and-invoice-processing)
- In the initial review, 356 mentor checks and 211 of 212 independent checks passed. Whole-collection deep copying left normalized orders sharing one copied item list when their source orders shared a list. The mentor's representation-based fixture loader lost that sharing. The learner independently replaced the copy with a new dictionary and item list per order. ChatGPT revised the loader to preserve shared references and added 14 regression checks.
- Codex reran both scripts on CPython 3.14.9. All 370 mentor checks in 14 groups and all 212 independent checks passed. Three separate mutation probes passed. The in-memory control with the old copy produced 367 passes and three expected failures. Integer-paisa calculations matched all eight invoice lines, four invoices, and the summary. Recorded the separate Decimal precision probes and preserved both Python files. [Verification](exercises/phase-01-python-foundations/exercise-07-ecommerce-order-invoice-processing/README.md#verified-results-and-completion)
- Marked Exercise 07 complete. Exercises 06 and 07 account for 481 checks in the current mentor suites across their recorded runs. Lesson 3 remains in progress. Exercise 08 — Role-Based Permissions and API Event Processing is the next learning activity and has not started.

## 2026-12-11 — Exercise 08 initialization

- Added the specification and starter for Exercise 08. The starter contains the supplied four roles, 20 permission entries, eight users, 24 requests, filter settings, and seven task headings. The README defines the tasks, 30 edge cases, unanswered complexity questions, and the 100-mark rubric. [Exercise 08](exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md)
- On CPython 3.14.9, an in-memory reference calculation verified the expected authorization outcomes, all 24 audit rows in order, summary, filtering, and pagination. Corrected two predicted resource counts to 11 for `posts` and 4 for `payments`. All other supplied checkpoints matched. The original starter data and rules were retained.
- Exercise 08 awaits learner implementation, starting with Task 1. The mentor will add tests after implementation. Lesson 3 remains in progress, and the consolidated assessment, interview preparation, and final lesson notes remain pending.

## 2026-12-14 — Exercise 08 independent review and completion

- The learner implemented all seven tasks with mentor guidance. ChatGPT authored the initial tests and awarded a revised **99.8/100**, including **2.80/3** for complexity. The learner corrected the initial pagination and cumulative permission storage explanations. The assessment record preserves the three mentor deductions. [Assessment](assessments/phase-01-python-foundations/README.md#exercise-08--role-based-permissions-and-api-event-processing)
- On CPython 3.14.9, Codex reproduced **963/963** original checks and verified **991/991** revised checks in 11 groups. The revised suite uses independently expected audit data for pagination, checks exact authorization extremes and types, and verifies shared-reference and fixture isolation. The learner's implementation was unchanged.
- An independent audit passed **382/382** checks, including all 24 starter audit records, all eight validation priorities, shared references, and pagination boundaries. The revised permanent suite detected all 20 in-memory mutations, including six the original suite missed. [Exercise verification](exercises/phase-01-python-foundations/exercise-08-role-based-permissions-and-api-event-processing/README.md#verified-results-and-completion)
- Marked Exercise 08 complete. Exercises 06–08 average **99.43/100** with **1,472** current permanent checks across their recorded runs. Lesson 3 remains in progress. The consolidated assessment is next, followed by interview preparation and final theory notes and review.

## 2026-12-15 — Lesson 03 documentation and completion evidence

- The learner reported completing all 19 theory topics, the consolidated theory assessment (**45.25/50, 90.5%**), and all ten interview topics (**94.5/100**). Both assessments passed. No reassessment was required. Exercises 06–08 retain the previously verified practical average of **99.43/100** and **1,472/1,472** permanent checks. [Assessment record](assessments/phase-01-python-foundations/lesson-03-language-fundamentals-assessment.md)
- Added the consolidated theory notes and interview record. Preserved the supplied code and scenarios, labelled added examples, and recorded gaps in the available questions and learner answers. Codex checked 33 runnable outputs and 18 additional assertions on CPython 3.14.9. These documentation checks are separate from the historical exercise checks and mentor scores. [Notes and verification](notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#verification)
- Learning and assessment are complete and the documentation is ready for final mentor review. Mentor review and Git publication remain pending. Lesson 04 — Functions and modularity is next and has not started. The updated learning plan prioritizes unfamiliar and backend-critical material and uses focused practice and risk-based testing. [Learner profile](LEARNER_PROFILE.md)

## 2026-12-15 — Lesson 03 mentor documentation follow-up

- The mentor accepted the learning coverage, assessments, interview results, and documentation structure. Recorded the recovered comprehension and user-matching examples, added the mentor's interview feedback, corrected the complexity notes, and added pagination and secure-update diagrams. [Lesson 03 verification](notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#verification)
- Six focused Python outputs matched and the original user fixture verified locally. The two new Mermaid diagrams passed structural checks. Final mentor documentation approval is pending review of these corrections. Lesson 04 has not started.

## 2026-12-15 — Lesson 03 final mentor approval

- Recorded the mentor's final approval of Lesson 03 — Python Language Fundamentals. Learning, the three independent practical exercises, assessments, interview preparation, and documentation are complete. No additional reassessment or documentation corrections are required. [Progress](PROGRESS.md)
- Mermaid rendering remains unavailable locally and is non-blocking. Existing scores and verification evidence were preserved. Git commit and push remain pending explicit learner authorization. Lesson 04 — Functions and modularity is next and has not started. [Lesson 03 verification](notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md#verification) · [Next lesson](ROADMAP.md#functions-and-modularity)
