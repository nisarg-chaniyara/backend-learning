# Documentation guide

Always use very simple English. Write short sentences and use familiar words. Begin with a plain explanation of the problem and the idea. Then define new terms and expand abbreviations on their first use. Explain needed backend basics in the lesson or link to a short prerequisite. The reader should be able to learn from these files without opening old conversations or looking elsewhere for basic explanations. Add technical depth after the basic idea is clear.

Use relatable analogies when they help. Label them as simplified mental models and explain meaningful limits. Move from the beginner explanation to developer usage and, where useful, internal engineering details. State which details are language guarantees and which depend on implementation, version, framework, or platform. Preserve accuracy when simplifying.

## Preserve examples and evidence

- Use the examples the learner studied when their source is available. Keep meaningful names, values, object structures, predictions, observed outputs, and incorrect versions that teach a lesson. Explain why the incorrect version fails.
- Keep a sound existing example when the original is unavailable. Ask for the original if it is needed to explain a specific point. Add an example when it teaches something new or shows a useful application.
- Label whether a result was observed by the learner, predicted, illustrative, or checked during a new run. Record the runtime when results depend on it. Avoid claims about past learning without evidence.

## Code and diagrams

- Give each major programming concept a small, runnable demonstration when feasible. Label expected output before verification and record actual output after checking. Avoid mixing a demonstration with an independent exercise or giving away assessment answers.
- State what the example shows, give complete runnable code and its output, then walk through important steps in order. Explain the internal changes and why the output follows. Identify new objects, references that move or disappear, and objects that stay alive. Group larger examples by task and skip repeating basic syntax.
- Increase complexity gradually. Use a basic case, a variation, a common incorrect approach and its correction, an edge case, and a realistic backend use where applicable. Keep frameworks out of basic examples unless needed.
- Use GitHub-readable Markdown diagrams, such as Mermaid flowcharts and sequence diagrams, ASCII references, before-and-after views, or comparison tables. Graphs must use verified values or clearly labeled illustrative data. Label arrows and mark simplified memory views as conceptual. Check diagram syntax and relationships. Report actual rendering separately when checked. Keep visuals in Markdown when practical and avoid extra files or dependencies.
- Connect mechanisms to fictional backend scenarios such as inventory, requests, logging, caching, orders, or payments. Explain relevant performance and security implications and use fictional data.
- Describe the tempting assumption behind a mistake, reproduce it with a simple example, explain what happens, and show how to avoid it. Compare easily confused concepts with concrete behavior.
- Use short paragraphs, descriptive headings, consistent terms, and labeled code fences. Skip filler, decorative visuals, unsupported claims, and arbitrary length targets.

## Standard lesson format

Use the [lesson template](templates/lesson-notes.md) and omit sections that do not apply.

Start with objectives and prerequisites. For a major concept, explain what it is, why it is useful, and the problem it solves. Add a simple mental model, then a diagram, runnable code, output, and a walkthrough where helpful. Build up to internals, common mistakes, backend uses, and takeaways. Adapt the order and depth to the topic. Close the lesson with practice and interview links, references, learning status, and verification.

A short supporting-skills note may use purpose, syntax, example, explanation, risks, verification, and references. Interview preparation should include a simple answer, a technical explanation, examples, a common misconception, follow-ups, and backend relevance where helpful. Keep unsolved assessments separate.

## Practical exercise documentation

Give each exercise a dedicated `README.md`. Use the [exercise template](templates/independent-exercise.md). Name the lesson and explain the problem, objectives, requirements, examples, expected outputs, constraints, and completion criteria. Add a flow diagram, edge cases, or unanswered complexity questions when they fit the actual exercise. Include run instructions for the starter and test instructions once tests exist.

Use this structure for Python:

```text
exercise-XX-exercise-name/
├── README.md
├── main.py
└── test_main.py
```

Create the README and starter at setup. Add `test_main.py` at the agreed stage of the learning workflow. Keep the starter and early documentation free of solution code or tests that give away the work. For another language or framework, use its normal implementation and test filenames and keep the dedicated README.

The phase README is an index. Link to each exercise and list its number, name, lesson, scope, concepts, and status where known. Store the task details and review evidence in the exercise README.

When reconstructing an older exercise, name the sources. Mark which instructions were preserved and which behaviors were recovered from code or tests. State what is missing. Ask the learner for the original prompt if an essential requirement is unclear. Keep expected outputs separate from dated runtime observations, and preserve the existing record of assistance and completion.

## Learning depth

| Level | Coverage |
| --- | --- |
| 1 — Essential concepts | Explain in detail. Include examples, practice, and interview preparation. |
| 2 — Practical concepts | Explain the purpose and core behavior with a useful example. |
| 3 — Advanced internals | Build awareness or defer until the detail is needed. |

Keep the notes beginner-friendly even when the learner moves quickly through familiar topics. Keep deeper explanations available for the essential concepts.

## Evidence and sources

Start with official documentation for the installed version, language specifications, standards, proposals, and official source. Use official release notes and issue trackers for version-sensitive checks. Use community discussion as supplemental context. For each checked reference, record title, URL, version, status, and actual check date. Mark unchecked references and uncertain claims explicitly. Obtain approval before external research.

For local verification, record environment, command, scope, results, skipped or failed checks, and limits. Avoid invented outputs or claims. Track notes, conceptual learning, independent practice, assessment, and mastery separately.
