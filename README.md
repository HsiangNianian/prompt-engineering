# Prompt Engineering

Reproducible experiments for comparing prompt variants while task, context, model, and runtime
conditions stay fixed.

This repository is one layer in a broader agent-engineering stack. Its job is narrow: represent
instruction strategies as data, render them deterministically, run controlled comparisons through
the OpenAI Responses API, and keep evaluation claims inspectable.

## Status

Early alpha. The repository contains a working typed experiment model, two example variants, an
offline renderer, an online comparison CLI, a provider boundary, tests, and a transparent keyword
coverage evaluator. It does not yet provide durable run storage, statistical comparison, or a
general-purpose benchmark.

## Scope

This project owns:

- named and reviewable prompt variants;
- deterministic rendering from case variables;
- controlled same-input comparisons;
- provider-neutral experiment records;
- small evaluators whose limitations are explicit;
- reproducible commands and fixtures.

It does not own:

- retrieval, memory, context compression, or token allocation — **context engineering**;
- tools, permissions, sandboxes, retries, or audit systems — **harness engineering**;
- iterative observe/act/verify/stop behavior — **loop engineering**;
- multi-agent routing, shared state, or handoffs — **graph engineering**;
- runtime creation, pruning, or rewiring of roles — **emergence engineering**;
- translation of human goals, constraints, authority, and evidence into executable contracts —
  **intent engineering**.

Those layers may consume prompt artifacts, but changing them during a prompt comparison would
confound the experiment. See [Concepts and boundaries](docs/concepts/README.md) for the shared
vocabulary.

## Quick start

Requirements: Python 3.12 or newer and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run prompt-engineering variants
uv run prompt-engineering render \
  --variant evidence-first \
  --task "Explain why a DAG cannot contain a directed cycle."
```

Rendering is offline. To make a live API call, copy the example configuration and add a real key.
If the model is served through a Responses API-compatible gateway, also set `OPENAI_BASEURL` in
`.env`; otherwise leave it blank to retain the OpenAI SDK default endpoint.

```bash
cp .env.example .env
uv run prompt-engineering run \
  --task "Explain why a DAG cannot contain a directed cycle." \
  --expected "cycle" \
  --expected "directed"
```

The `run` command compares both built-in variants by default. Repeat `--variant` to select a subset,
and add `--json` for serializable results:

```bash
uv run prompt-engineering run \
  --variant baseline \
  --variant evidence-first \
  --task "Explain a topological sort." \
  --expected "ordering" \
  --json
```

## Configuration

Configuration is loaded by `pydantic-settings` from environment variables and an optional `.env`
file in the current directory.

| Variable | Required | Default | Purpose |
| --- | --- | --- | --- |
| `OPENAI_API_KEY` | For `run` only | None | Authenticates OpenAI API requests |
| `OPENAI_MODEL` | No | `gpt-5.6` | Model sent to `client.responses.create` |
| `OPENAI_BASEURL` | No | None | Overrides the OpenAI client base URL for a compatible endpoint |

`.env` is ignored by Git. Never commit credentials. Process environment variables take precedence
over values in the file. Blank `OPENAI_BASEURL` values are normalized to unset. When a custom URL
is provided, `OpenAIResponsesProvider` passes it directly to the SDK as `base_url`; the endpoint
must implement the OpenAI Responses API.

## How it works

```text
PromptVariant + PromptCase
           │ render
           ▼
     RenderedPrompt
           │ OpenAI Responses API
           ▼
       ModelOutput
           │ deterministic evaluator
           ▼
    ExperimentResult
```

`ExperimentRunner` depends on the small `PromptProvider` protocol. Production use supplies
`OpenAIResponsesProvider`; tests inject a fake provider. This keeps experiment semantics testable
without network access or credentials.

The built-in experiment compares a `baseline` instruction with an `evidence-first` instruction.
Both receive the same task. Expected-term coverage is deliberately only a smoke metric: a response
can mention every term and still be wrong.

## Python API

```python
from prompt_engineering import ExperimentRunner, build_comparison
from prompt_engineering.config import Settings
from prompt_engineering.provider import OpenAIResponsesProvider

experiment = build_comparison(
    "Explain a topological sort.",
    expected_terms=("ordering", "edge"),
)
runner = ExperimentRunner(OpenAIResponsesProvider(Settings()))
for result in runner.run(experiment):
    print(result.prompt.variant_name, result.evaluation.coverage)
```

## Development

```bash
uv sync
uv run ruff format --check .
uv run ruff check .
uv run pytest
```

Use `uv run ruff format .` before submitting changes. Tests do not contact OpenAI.

## Repository layout

```text
.
├── docs/
│   ├── concepts/README.md        # Definitions and neighboring-layer boundaries
│   └── roadmap/README.md         # Milestone-oriented implementation plan
├── examples/
│   ├── README.md
│   └── render_variants.py        # Credential-free rendering example
├── experiments/
│   ├── README.md                 # Future versioned experiment specifications
│   └── evals/README.md           # Evaluator contracts and limitations
├── src/prompt_engineering/
│   ├── catalog.py                # Built-in comparison variants
│   ├── cli.py                    # `prompt-engineering` command
│   ├── config.py                 # `.env` and environment settings
│   ├── evaluation.py             # Deterministic smoke evaluator
│   ├── models.py                 # Typed experiment domain
│   ├── provider.py               # OpenAI Responses API adapter
│   └── runner.py                 # Variant × case execution
├── tests/                        # Offline unit and integration tests
├── .env.example
├── pyproject.toml
└── uv.lock
```

## Roadmap

The planned sequence is:

1. Persist reproducible run manifests and results.
2. Add schema, exact-match, and calibrated rubric evaluators.
3. Add baseline regression thresholds for quality, cost, and latency.
4. Define stable export contracts for sibling agent-engineering layers.

See the [detailed roadmap](docs/roadmap/README.md) for acceptance-oriented tasks. The directory
placeholders are intentional: they reserve stable homes for concepts, specifications, examples,
and evaluations without claiming those capabilities already exist.

## License

[MIT](LICENSE)
