"""Command-line entry point for inspecting and running prompt comparisons."""

import argparse
import json
import sys
from collections.abc import Sequence

from prompt_engineering.catalog import DEFAULT_VARIANTS, build_comparison
from prompt_engineering.config import MissingAPIKeyError, Settings
from prompt_engineering.provider import OpenAIResponsesProvider
from prompt_engineering.runner import ExperimentRunner


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="prompt-engineering",
        description="Render and compare controlled prompt variants.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    variants = subparsers.add_parser("variants", help="List built-in prompt variants.")
    variants.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")

    render = subparsers.add_parser("render", help="Render a variant without calling an API.")
    render.add_argument("--task", required=True, help="Task inserted into the prompt template.")
    render.add_argument(
        "--variant",
        choices=[variant.name for variant in DEFAULT_VARIANTS],
        default="baseline",
    )

    run = subparsers.add_parser("run", help="Run a same-input comparison with OpenAI.")
    run.add_argument("--task", required=True, help="Task sent to every selected variant.")
    run.add_argument(
        "--variant",
        action="append",
        choices=[variant.name for variant in DEFAULT_VARIANTS],
        help="Variant to run; repeat to select several. Defaults to all variants.",
    )
    run.add_argument(
        "--expected",
        action="append",
        default=[],
        help="Expected response term for transparent coverage scoring; repeat as needed.",
    )
    run.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    return parser


def _print_variants(as_json: bool) -> None:
    if as_json:
        print(json.dumps([variant.model_dump() for variant in DEFAULT_VARIANTS], indent=2))
        return
    for variant in DEFAULT_VARIANTS:
        print(f"{variant.name}: {variant.description}")


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "variants":
        _print_variants(args.json)
        return 0

    experiment = build_comparison(
        args.task,
        expected_terms=getattr(args, "expected", ()),
        variant_names=[args.variant] if isinstance(args.variant, str) else args.variant,
    )

    if args.command == "render":
        prompt = experiment.variants[0].render(experiment.cases[0].variables)
        print(prompt.model_dump_json(indent=2))
        return 0

    try:
        provider = OpenAIResponsesProvider(Settings())
    except MissingAPIKeyError as error:
        print(f"Configuration error: {error}", file=sys.stderr)
        return 2

    results = ExperimentRunner(provider).run(experiment)
    if args.json:
        print(json.dumps([result.model_dump(mode="json") for result in results], indent=2))
        return 0

    for index, result in enumerate(results):
        if index:
            print()
        print(
            f"[{result.prompt.variant_name}] model={result.output.model} "
            f"coverage={result.evaluation.coverage:.0%} elapsed={result.elapsed_ms:.1f}ms"
        )
        print(result.output.text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
