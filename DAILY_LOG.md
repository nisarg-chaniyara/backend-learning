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
- The learner approved targeted documentation corrections based on the review. Manual staging, staged-diff review, the first commit, the first push, and remote write access verification remain pending.
