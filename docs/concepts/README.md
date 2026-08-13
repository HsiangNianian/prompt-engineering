# Concepts and boundaries

Prompt engineering studies how instruction wording changes model behavior while the surrounding
conditions stay controlled.

This research and learning repository treats a prompt as a testable artifact rather than a
collection of preferred phrases.

The implementation is an executable reference prototype. Its small domain model makes experiment
assumptions inspectable; it is not a claim that prompt evaluation is solved.

## Core terms

- A **variant** is a named instruction strategy and input template.
- A **case** supplies the same variables and expectations to every selected variant.
- An **experiment** is the Cartesian comparison of variants and cases.
- A **rendered prompt** is the immutable instructions/input pair sent to the provider.
- An **evaluation** records an inspectable measurement. Keyword coverage is only the first smoke
  evaluator; it is not a general quality score.

## Controlled comparison

A useful prompt comparison changes one instruction strategy at a time. Model, task, context, tools,
sampling policy, and evaluator should otherwise remain fixed and be recorded.

If those conditions change, results should be treated as a new experiment rather than appended to
the old one.

## Neighboring engineering layers

| Layer | Question it owns | Outside this repository |
| --- | --- | --- |
| Prompt | How does instruction expression affect behavior? | This repository's scope |
| Context | What information is selected, ordered, remembered, or omitted? | Retrieval and memory |
| Harness | What tools, permissions, isolation, and recovery are available? | Runtime governance |
| Loop | How does one agent observe, act, verify, and stop? | Iterative control flow |
| Graph | How do multiple loops coordinate and exchange state? | Multi-agent topology |
| Emergence | How may roles and topology adapt at runtime? | Bounded self-organization |
| Intent | How are goals, constraints, authority, and evidence compiled? | Goal contracts |

Prompt experiments can provide evidence to these layers, but should not absorb their
responsibilities.
