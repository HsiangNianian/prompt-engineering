import pytest
from pydantic import ValidationError

from prompt_engineering.models import Experiment, PromptCase, PromptRenderError, PromptVariant


def test_variant_renders_case_variables() -> None:
    variant = PromptVariant(
        name="concise",
        description="A compact answer.",
        instructions="Be concise.",
        input_template="Explain {topic} to {audience}.",
    )

    prompt = variant.render({"topic": "graphs", "audience": "a Python developer"})

    assert prompt.variant_name == "concise"
    assert prompt.instructions == "Be concise."
    assert prompt.input == "Explain graphs to a Python developer."


def test_variant_reports_missing_template_variable() -> None:
    variant = PromptVariant(
        name="example",
        description="Example.",
        instructions="Answer.",
        input_template="Explain {topic}.",
    )

    with pytest.raises(PromptRenderError, match="topic"):
        variant.render({})


def test_experiment_rejects_duplicate_variant_names() -> None:
    variant = PromptVariant(name="same", description="One.", instructions="Answer.")

    with pytest.raises(ValidationError, match="variant names must be unique"):
        Experiment(
            slug="duplicate-test",
            objective="Reject ambiguous result identities.",
            variants=(variant, variant),
            cases=(PromptCase(id="case", variables={"task": "Test."}),),
        )
