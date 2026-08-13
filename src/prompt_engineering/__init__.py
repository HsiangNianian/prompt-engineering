"""Tools for controlled prompt-variant experiments."""

from prompt_engineering.catalog import DEFAULT_VARIANTS, build_comparison
from prompt_engineering.models import (
    Experiment,
    ExperimentResult,
    ModelOutput,
    PromptCase,
    PromptVariant,
    RenderedPrompt,
)
from prompt_engineering.runner import ExperimentRunner

__all__ = [
    "DEFAULT_VARIANTS",
    "Experiment",
    "ExperimentResult",
    "ExperimentRunner",
    "ModelOutput",
    "PromptCase",
    "PromptVariant",
    "RenderedPrompt",
    "build_comparison",
]

__version__ = "0.1.0"
