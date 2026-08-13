"""Domain models for prompt variants and controlled experiments."""

from collections.abc import Mapping

from pydantic import BaseModel, ConfigDict, Field, model_validator


class PromptRenderError(ValueError):
    """Raised when a prompt case cannot satisfy a variant template."""


class RenderedPrompt(BaseModel):
    """The exact instructions and input sent to a model."""

    model_config = ConfigDict(frozen=True)

    variant_name: str
    instructions: str
    input: str


class PromptVariant(BaseModel):
    """A named prompt strategy with a parameterized input template."""

    model_config = ConfigDict(frozen=True)

    name: str = Field(pattern=r"^[a-z0-9][a-z0-9_-]*$")
    description: str = Field(min_length=1)
    instructions: str = Field(min_length=1)
    input_template: str = Field(default="{task}", min_length=1)

    def render(self, variables: Mapping[str, str]) -> RenderedPrompt:
        """Render this variant without changing its instructions."""

        try:
            rendered_input = self.input_template.format_map(dict(variables))
        except KeyError as error:
            missing_name = error.args[0]
            raise PromptRenderError(
                f"Variant {self.name!r} requires the missing variable {missing_name!r}."
            ) from error

        return RenderedPrompt(
            variant_name=self.name,
            instructions=self.instructions,
            input=rendered_input,
        )


class PromptCase(BaseModel):
    """One input and its lightweight, inspectable evaluation expectations."""

    model_config = ConfigDict(frozen=True)

    id: str = Field(pattern=r"^[a-z0-9][a-z0-9_-]*$")
    variables: dict[str, str]
    expected_terms: tuple[str, ...] = ()


class Experiment(BaseModel):
    """A controlled comparison of prompt variants over the same cases."""

    model_config = ConfigDict(frozen=True)

    slug: str = Field(pattern=r"^[a-z0-9][a-z0-9_-]*$")
    objective: str = Field(min_length=1)
    variants: tuple[PromptVariant, ...] = Field(min_length=1)
    cases: tuple[PromptCase, ...] = Field(min_length=1)

    @model_validator(mode="after")
    def names_are_unique(self) -> "Experiment":
        variant_names = [variant.name for variant in self.variants]
        case_ids = [case.id for case in self.cases]
        if len(variant_names) != len(set(variant_names)):
            raise ValueError("Experiment variant names must be unique.")
        if len(case_ids) != len(set(case_ids)):
            raise ValueError("Experiment case IDs must be unique.")
        return self


class ModelOutput(BaseModel):
    """Provider-neutral output used by the experiment runner."""

    model_config = ConfigDict(frozen=True)

    response_id: str
    model: str
    text: str
    input_tokens: int | None = None
    output_tokens: int | None = None


class KeywordEvaluation(BaseModel):
    """Transparent expected-term coverage for one response."""

    model_config = ConfigDict(frozen=True)

    expected_terms: tuple[str, ...]
    covered_terms: tuple[str, ...]
    missing_terms: tuple[str, ...]
    coverage: float = Field(ge=0.0, le=1.0)


class ExperimentResult(BaseModel):
    """A complete, serializable record of one variant/case execution."""

    model_config = ConfigDict(frozen=True)

    experiment_slug: str
    case_id: str
    prompt: RenderedPrompt
    output: ModelOutput
    evaluation: KeywordEvaluation
    elapsed_ms: float = Field(ge=0.0)
