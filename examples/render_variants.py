"""Render the built-in variants without making an API request."""

from prompt_engineering import build_comparison


def main() -> None:
    experiment = build_comparison("Explain why a DAG cannot contain a directed cycle.")
    case = experiment.cases[0]
    for variant in experiment.variants:
        prompt = variant.render(case.variables)
        print(prompt.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
