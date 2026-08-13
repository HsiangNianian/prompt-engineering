# Evaluations

Evaluation definitions live here once they can be serialized independently of Python code.

The current keyword-coverage evaluator is intentionally modest: it verifies whether expected terms
appear, case-insensitively, and reports missing terms. It cannot judge correctness, reasoning,
clarity, or safety. Treat its score as a smoke signal, never as a quality benchmark.

Planned evaluators include exact-match fixtures, Pydantic schema validation, deterministic
repository checks, and human-reviewed rubrics with calibration examples.
