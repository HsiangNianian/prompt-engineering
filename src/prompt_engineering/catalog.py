"""Small built-in catalog used by the CLI and examples."""

from collections.abc import Iterable

from prompt_engineering.models import Experiment, PromptCase, PromptVariant

BASELINE = PromptVariant(
    name="baseline",
    description="A direct instruction with no prescribed answer structure.",
    instructions="Answer the user's task accurately and concisely.",
)

EVIDENCE_FIRST = PromptVariant(
    name="evidence-first",
    description="Makes assumptions, evidence, and a final check explicit.",
    instructions=(
        "Answer the user's task accurately and concisely. State any necessary assumptions, "
        "support important claims with evidence available in the request, and check the final "
        "answer against the requested outcome before responding."
    ),
)

DEFAULT_VARIANTS = (BASELINE, EVIDENCE_FIRST)


def build_comparison(
    task: str,
    *,
    expected_terms: Iterable[str] = (),
    variant_names: Iterable[str] | None = None,
) -> Experiment:
    """Build the repository's default same-input prompt comparison."""

    catalog = {variant.name: variant for variant in DEFAULT_VARIANTS}
    names = tuple(variant_names) if variant_names is not None else tuple(catalog)
    unknown = sorted(set(names) - catalog.keys())
    if unknown:
        raise ValueError(f"Unknown prompt variant(s): {', '.join(unknown)}")

    return Experiment(
        slug="default-comparison",
        objective="Compare instruction strategies while keeping the task and runtime fixed.",
        variants=tuple(catalog[name] for name in names),
        cases=(
            PromptCase(
                id="cli-task",
                variables={"task": task},
                expected_terms=tuple(expected_terms),
            ),
        ),
    )
