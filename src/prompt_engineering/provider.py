"""LLM provider boundary backed by the OpenAI Responses API."""

from typing import Protocol

from openai import OpenAI

from prompt_engineering.config import Settings
from prompt_engineering.models import ModelOutput, RenderedPrompt


class PromptProvider(Protocol):
    """Minimal provider contract required by the experiment runner."""

    def generate(self, prompt: RenderedPrompt) -> ModelOutput:
        """Generate one response for an exactly rendered prompt."""


class OpenAIResponsesProvider:
    """Call OpenAI through ``client.responses.create``."""

    def __init__(self, settings: Settings, client: OpenAI | None = None) -> None:
        self._settings = settings
        self._client = client or OpenAI(
            api_key=settings.require_api_key(),
            base_url=settings.openai_baseurl,
        )

    def generate(self, prompt: RenderedPrompt) -> ModelOutput:
        response = self._client.responses.create(
            model=self._settings.openai_model,
            instructions=prompt.instructions,
            input=prompt.input,
        )
        usage = response.usage
        return ModelOutput(
            response_id=response.id,
            model=response.model,
            text=response.output_text,
            input_tokens=usage.input_tokens if usage is not None else None,
            output_tokens=usage.output_tokens if usage is not None else None,
        )
