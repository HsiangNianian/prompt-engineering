"""Execution service for prompt experiments."""

from time import perf_counter

from prompt_engineering.evaluation import evaluate_keywords
from prompt_engineering.models import Experiment, ExperimentResult
from prompt_engineering.provider import PromptProvider


class ExperimentRunner:
    """Run every variant against every case through an injected provider."""

    def __init__(self, provider: PromptProvider) -> None:
        self._provider = provider

    def run(self, experiment: Experiment) -> list[ExperimentResult]:
        results: list[ExperimentResult] = []
        for case in experiment.cases:
            for variant in experiment.variants:
                prompt = variant.render(case.variables)
                started_at = perf_counter()
                output = self._provider.generate(prompt)
                elapsed_ms = (perf_counter() - started_at) * 1000
                results.append(
                    ExperimentResult(
                        experiment_slug=experiment.slug,
                        case_id=case.id,
                        prompt=prompt,
                        output=output,
                        evaluation=evaluate_keywords(output.text, case.expected_terms),
                        elapsed_ms=elapsed_ms,
                    )
                )
        return results
