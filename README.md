# Backend engineering learning workspace

A portable workspace for a Flutter and Dart developer learning to design, implement, test, debug, secure, deploy, and scale backend systems independently. The learner writes the code in VS Code. A learning mentor teaches and assesses on request. A repository assistant reviews code, verifies relevant behavior locally, and maintains records. Committed repository files are the durable learning record on the private GitHub repository.

## Learning path

The [roadmap](ROADMAP.md) covers Python foundations, web and networking, backend fundamentals, databases, FastAPI, Django, Django REST Framework, Flask, JavaScript and TypeScript, Node.js and Express, DevOps, and system design. Start familiar topics with a short diagnostic. For new topics, work from a simple example to internal behavior, independent practice, debugging, and assessment. Learn supporting tools during practical work.

Lesson 03 learning, assessment, and documentation are complete with final mentor approval. Lesson 04 — Functions and modularity is next and has not started. [Lesson 03 notes](notes/phase-01-python-foundations/lesson-03-python-language-fundamentals.md) · [Progress](PROGRESS.md) · [Next topic](ROADMAP.md#functions-and-modularity)

## Run Python examples

The current environment uses CPython 3.14.9, native `venv`, and pip 26.2.2. On macOS or another POSIX shell, activate the existing environment from the repository root with `source .venv/bin/activate`. In Windows PowerShell, use `.venv\Scripts\Activate.ps1` after creating a local environment. For a new machine with a compatible Python installation, create a fresh local environment with `python -m venv .venv`. Use VS Code’s interpreter selector if needed. Lesson 1 requires only the standard library.

Save a lesson example in a local scratch file or run it in an interactive session. From the repository root on macOS, `.venv/bin/python -B path/to/example.py` uses the intended interpreter regardless of activation. Replace the example path with the actual file. Compare the output to the note.

## Find material and request review

| Location | Purpose |
| --- | --- |
| [Notes](notes/phase-01-python-foundations/README.md) | Current lessons and worked teaching examples |
| [Exercises](exercises/phase-01-python-foundations/README.md) | Independent practice requirements and future learner implementations |
| [Assessments](assessments/phase-01-python-foundations/README.md) | Practical assessment requirements and future evidence |
| [Interview preparation](interview-preparation/phase-01-python-foundations/README.md) | Phase-specific revision |
| [Projects](projects/README.md) | Learner-built project work as it is introduced |
| [Documentation guide](resources/documentation-guide.md) · [Glossary](resources/glossary.md) · [Templates](resources/templates/lesson-notes.md) | Documentation and terminology |

For review, give the assistant the exercise requirements, implementation path, attempted cases, observed output, and any questions. Ask for findings and hints first. To continue in another assistant or on another machine, open [AGENTS.md](AGENTS.md), [HANDOFF.md](HANDOFF.md), [PROGRESS.md](PROGRESS.md), [DAILY_LOG.md](DAILY_LOG.md), and [LEARNER_PROFILE.md](LEARNER_PROFILE.md) before resuming. [CLAUDE.md](CLAUDE.md) declares the shared instruction import.

## Manual Git workflow

Create and verify `.gitignore` before staging. Confirm that `.venv`, secrets, generated files, and local artifacts stay out of the commit. Review the repository, branch, remote, status, and staged and unstaged changes manually. Commit reviewed files and push only after verification. [Progress](PROGRESS.md) records the current Git evidence and pending checks.
