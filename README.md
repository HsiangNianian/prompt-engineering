# Prompt Engineering

Executable prompt-engineering research for learning, controlled experiments, and agent development.

This repository studies how instruction wording changes model behavior while task, context, model,
and runtime conditions stay fixed. It treats prompts as testable artifacts, not bags of preferred
phrases.

## Status

Early alpha. The code is an executable research and reference prototype: small enough to inspect,
real enough to run, and explicit about weak evidence. It is not presented as a mature experiment
platform or production evaluation service.

Today it provides typed experiment models, two prompt variants, offline rendering, an OpenAI
Responses API adapter, a comparison CLI, tests, and a transparent keyword-coverage evaluator.

It does not yet persist runs, estimate uncertainty, compare regressions, or provide a
general-purpose benchmark. The checked-in code defines the current claim boundary.

## Who this is for

- **Agent newcomers** who want a runnable path from prompt text to a controlled comparison.
- **Agent developers** who need inspectable reference code for prompt artifacts and provider calls.
- **Frontier researchers** who want a small testbed for hypotheses about instruction behavior.

You should be comfortable reading Python and questioning evaluation claims. If you need a hosted
prompt platform, production observability, or a complete agent framework, this repository is not
that product.

## Choose a path

### Learn

Start by listing and rendering the built-in variants. Read the resulting `instructions` and `input`
as separate artifacts, then inspect why the keyword evaluator is only a smoke signal.

Continue with [Concepts and boundaries](docs/concepts/README.md) to learn `variant`, `case`,
`experiment`, `rendered prompt`, and `evaluation` without mixing prompt work with neighboring agent
layers.

### Build

Use the Pydantic models, `PromptProvider` protocol, and `ExperimentRunner` as reference parts for a
larger tool. The seams are intentionally visible so you can replace the provider or evaluator.

Treat this code as a reference prototype, not a compatibility promise. Pin the version, retain your
own result schema, and add the operational controls required by your application.

### Research

State a falsifiable hypothesis, change one instruction strategy, and keep the case, model, context,
tools, sampling policy, and evaluator fixed. A new control condition means a new experiment.

Use the built-in comparison as a starting specimen. Extend it only when the new metric records its
assumptions and limitations. The [roadmap](docs/roadmap/README.md) lists the missing evidence
infrastructure.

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
Set `OPENAI_BASEURL` only when using a Responses API-compatible gateway.

```bash
cp .env.example .env
uv run prompt-engineering run \
  --task "Explain why a DAG cannot contain a directed cycle." \
  --expected "cycle" \
  --expected "directed"
```

`run` compares both built-in variants by default. Repeat `--variant` to select a subset, and add
`--json` for serializable results.

```bash
uv run prompt-engineering run \
  --variant baseline \
  --variant evidence-first \
  --task "Explain a topological sort." \
  --expected "ordering" \
  --json
```

## Configuration

`pydantic-settings` loads process environment variables and an optional `.env` file in the current
directory.

| Variable | Required | Default | Purpose |
| --- | --- | --- | --- |
| `OPENAI_API_KEY` | For `run` only | None | Authenticates OpenAI API requests |
| `OPENAI_MODEL` | No | `gpt-5.6` | Model sent to `client.responses.create` |
| `OPENAI_BASEURL` | No | None | Overrides the SDK base URL for a compatible endpoint |

`.env` is ignored by Git. Process variables take precedence. A blank `OPENAI_BASEURL` becomes
unset; a nonblank value is passed to the OpenAI SDK as `base_url`.

## Experiment model

```text
PromptVariant + PromptCase
           │ render
           ▼
     RenderedPrompt
           │ PromptProvider
           ▼
       ModelOutput
           │ evaluator
           ▼
    ExperimentResult
```

A `PromptVariant` is a named instruction strategy and input template. A `PromptCase` supplies the
same variables and expected terms to every selected variant.

`ExperimentRunner` executes every variant against every case. Production use supplies
`OpenAIResponsesProvider`; tests inject a fake provider and make no network requests.

The provider calls `client.responses.create`. Each result retains the rendered prompt, model text,
response ID, available token counts, keyword coverage, and elapsed time.

The built-in `baseline` and `evidence-first` variants receive the same task. Keyword coverage can
show missing terms, but it cannot establish correctness, reasoning quality, clarity, or safety.

## Scope and boundaries

This repository owns named prompt variants, deterministic rendering, controlled same-input
comparisons, provider-neutral result records, inspectable evaluators, and reproducible fixtures.

| Layer | Question it owns | Boundary here |
| --- | --- | --- |
| Prompt | How does instruction expression affect behavior? | This repository |
| Context | What is selected, ordered, remembered, or omitted? | Retrieval and memory |
| Harness | What tools, permissions, isolation, and recovery exist? | Runtime governance |
| Loop | How does one agent observe, act, verify, and stop? | Iterative control flow |
| Graph | How do multiple loops coordinate and exchange state? | Multi-agent topology |
| Emergence | How may roles and topology adapt at runtime? | Bounded self-organization |
| Intent | How are goals, constraints, authority, and evidence compiled? | Goal contracts |

These layers may consume prompt artifacts. Changing them during a prompt comparison would confound
the experiment, so they remain explicit non-goals here.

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

## Open research questions

These questions are deliberately specific to prompt interventions. They are research directions,
not capabilities claimed by the current prototype.

1. **Transfer:** When does a prompt variant's effect survive a change of model, language, or task
   family while the other controls remain fixed?
2. **Minimal intervention:** How can instruction edits be represented semantically, so an observed
   effect can be attributed to more than a noisy text diff?
3. **Evaluation validity:** Which evaluator contracts separate genuine instruction following from
   verbosity, style matching, and keyword gaming?
4. **Stability:** How many repeated trials are needed before a prompt effect is distinguishable from
   sampling variance or provider drift?
5. **Composition:** When two useful instruction strategies are combined, which effects reinforce,
   cancel, or create a new failure mode?

## Development

```bash
uv sync
uv run ruff format --check .
uv run ruff check .
uv run pytest
uv build
```

Use `uv run ruff format .` before submitting changes. Tests do not contact OpenAI.

## Repository layout

```text
.
├── docs/
│   ├── concepts/README.md        # Vocabulary and neighboring-layer boundaries
│   └── roadmap/README.md         # Evidence-oriented research roadmap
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

The next steps are durable run manifests, versioned evaluator contracts, baseline regression
reports, and stable exports for sibling agent-engineering layers.

See the [detailed roadmap](docs/roadmap/README.md). Its unchecked items are missing capabilities,
not implied features. Directory placeholders reserve future research surfaces without claiming
their implementation.

## License

[MIT](LICENSE)
