# Learner profile

The learner is an experienced Flutter and Dart developer with mobile development, REST API integration, JSON serialization and deserialization, authentication, state management, Clean Architecture, Firebase, Git and GitHub, debugging, and deployment experience. They have some exposure to Python and FastAPI. Everyday Git experience is established by self-report. Its depth has yet to be formally assessed.

The aim is to independently design, implement, test, debug, secure, deploy, maintain, and scale backend systems. Priorities include fundamentals, internal mechanisms, production behavior and failure modes, trade-offs, database engineering, architecture, testing, DevOps, system design, and interview readiness.

Use beginner-friendly, self-contained notes even when the learner’s pace is faster. Start with the problem, a relatable analogy if helpful, and a small example. Then explain important lines, internals, common mistakes, and real backend applications. Let the learner predict output, run code, and attempt exercises before review. Compare with Dart where useful and check runtime differences explicitly. Use short diagnostics for familiar concepts and teach supporting tools when a practical task calls for them.

Initial friction in Lesson 1 involved nested shallow copies, shared references, mutation visible through aliases, and why reassignment leaves the original object alone. Subsequent conceptual explanations were correct. See [current progress](PROGRESS.md) for practical evidence and outstanding work.

The learner uses VS Code on Apple Silicon macOS with the existing native virtual environment and pip. They write implementations and tests, debug, and perform Git operations. Follow [workspace boundaries](AGENTS.md#workspace-environment-and-git) for approvals, configuration, and external access.

## Learning approach for upcoming lessons

Move through familiar Python Foundations topics with a short diagnostic. Spend more time on unfamiliar and backend-critical concepts. Keep the L1 essential, L2 practical and L3 advanced learning priorities. Group related conceptual questions, use focused interview preparation, and keep examples and notes together. Reassess only when significant conceptual gaps remain.

Prefer one or two meaningful backend exercises per lesson. The learner writes the implementation independently. The mentor teaches, gives hints, reviews and assesses. Codex performs independent verification and consolidates the documentation. Choose automated tests for the normal path, boundaries and meaningful failure modes according to risk.

Follow the existing sequence toward web and networking, backend fundamentals, databases, FastAPI, Django, Django REST Framework, Flask, JavaScript and TypeScript, Node.js and Express, DevOps and system design. Keep the depth needed for backend engineering and the existing repository approval and safety rules. [Roadmap](ROADMAP.md) · [Documentation priorities](resources/documentation-guide.md#learning-depth)
