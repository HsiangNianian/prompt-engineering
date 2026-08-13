from prompt_engineering.catalog import build_comparison
from prompt_engineering.models import ModelOutput, RenderedPrompt
from prompt_engineering.runner import ExperimentRunner


class FakeProvider:
    def __init__(self) -> None:
        self.prompts: list[RenderedPrompt] = []

    def generate(self, prompt: RenderedPrompt) -> ModelOutput:
        self.prompts.append(prompt)
        return ModelOutput(
            response_id=f"response-{prompt.variant_name}",
            model="fake-model",
            text="A graph has nodes and edges.",
            input_tokens=10,
            output_tokens=6,
        )


def test_runner_compares_variants_and_scores_expected_terms() -> None:
    provider = FakeProvider()
    experiment = build_comparison("Define a graph.", expected_terms=("nodes", "edges", "path"))

    results = ExperimentRunner(provider).run(experiment)

    assert [result.prompt.variant_name for result in results] == ["baseline", "evidence-first"]
    assert len(provider.prompts) == 2
    assert all(result.evaluation.coverage == 2 / 3 for result in results)
    assert all(result.evaluation.missing_terms == ("path",) for result in results)
