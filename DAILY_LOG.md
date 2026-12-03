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
