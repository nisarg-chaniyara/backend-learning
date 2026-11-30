# Documentation guide

Write for someone new to the topic, including a first-time programmer. A reader should be able to learn using the lesson and linked prerequisites without conversation history. Start with ordinary English and explain the problem, purpose, operation, alternatives, when to use or avoid the technique, benefits, limitations, and failure modes. Introduce formal terms gradually. Expand acronyms on first use and add important terms to the alphabetical [glossary](glossary.md).

Use relatable analogies when they help. Label them as simplified mental models and explain meaningful limits. Move from the beginner explanation to developer usage and, where useful, internal engineering details. State which details are language guarantees and which depend on implementation, version, framework, or platform. Preserve accuracy when simplifying.

## Examples and visual explanations

- Give each major programming concept a small, runnable demonstration when feasible. Label expected output before verification and record actual output after checking. Avoid mixing a demonstration with an independent exercise or giving away assessment answers.
- Explain meaningful lines in execution order. Identify objects created or shared, what changes and when, why the output follows, and what a relevant edit would change. In larger examples explain logical blocks.
- Increase complexity gradually. Use a basic case, a variation, a common incorrect approach and its correction, an edge case, and a realistic backend use where applicable. Keep frameworks out of basic examples unless needed.
- Use diagrams and tables for relationships, flows, and concepts readers often confuse. Label arrows and preserve semantics. For example, a reference arrow shows which object is reached through a name. It conveys no memory layout.
- Connect mechanisms to fictional backend scenarios such as inventory, requests, logging, caching, orders, or payments. Explain relevant performance and security implications and use fictional data.
- Describe the tempting assumption behind a mistake, reproduce it with a simple example, explain what happens, and show how to avoid it. Compare easily confused concepts with concrete behavior.
- Use short paragraphs, descriptive headings, consistent terms, and labeled code fences. Skip filler, decorative visuals, unsupported claims, and arbitrary length targets.

## Standard lesson format

Use the [lesson template](templates/lesson-notes.md) and omit sections that do not apply.

1. Title, learning objectives, prerequisites.
2. Introduction, problem statement, and useful real-world analogy.
3. Conceptual explanation, terminology, and internal mechanism.
4. Basic runnable example, expected or verified output, and step-by-step explanation.
5. Additional examples, incorrect and corrected approaches, and edge cases.
6. Backend use, performance and security considerations, and comparisons.
7. Common misconceptions and mistakes with reproduction and prevention.
8. Independent practice links and interview preparation.
9. Key takeaways, terms, and quick revision notes.
10. Technical references, learning status, and verification status.

A short supporting-skills note may use purpose, syntax, example, explanation, risks, verification, and references. Interview preparation should include a simple answer, a technical explanation, examples, a common misconception, follow-ups, and backend relevance where helpful. Keep unsolved assessments separate.

## Evidence and sources

Start with official documentation for the installed version, language specifications, standards, proposals, and official source. Use official release notes and issue trackers for version-sensitive checks. Use community discussion as supplemental context. For each checked reference, record title, URL, version, status, and actual check date. Mark unchecked references and uncertain claims explicitly. Obtain approval before external research.

For local verification, record environment, command, scope, results, skipped or failed checks, and limits. Avoid invented outputs or claims. Track notes, conceptual learning, independent practice, assessment, and mastery separately.
