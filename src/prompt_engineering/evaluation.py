"""Simple, deterministic evaluators for experiment smoke tests."""

from prompt_engineering.models import KeywordEvaluation


def evaluate_keywords(text: str, expected_terms: tuple[str, ...]) -> KeywordEvaluation:
    """Measure case-insensitive expected-term coverage in a response."""

    normalized_text = text.casefold()
    covered = tuple(term for term in expected_terms if term.casefold() in normalized_text)
    missing = tuple(term for term in expected_terms if term.casefold() not in normalized_text)
    coverage = len(covered) / len(expected_terms) if expected_terms else 1.0
    return KeywordEvaluation(
        expected_terms=expected_terms,
        covered_terms=covered,
        missing_terms=missing,
        coverage=coverage,
    )
