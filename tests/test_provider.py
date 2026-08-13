from types import SimpleNamespace

from pydantic import SecretStr

from prompt_engineering.config import Settings
from prompt_engineering.models import RenderedPrompt
from prompt_engineering.provider import OpenAIResponsesProvider


class FakeResponses:
    def __init__(self) -> None:
        self.request: dict[str, str] | None = None

    def create(self, **kwargs):
        self.request = kwargs
        return SimpleNamespace(
            id="resp_test",
            model="gpt-test",
            output_text="Test response",
            usage=SimpleNamespace(input_tokens=4, output_tokens=2),
        )


def test_provider_uses_responses_api_with_rendered_prompt() -> None:
    responses = FakeResponses()
    client = SimpleNamespace(responses=responses)
    settings = Settings(
        openai_api_key=SecretStr("unused-test-key"),
        openai_model="gpt-test",
        _env_file=None,
    )
    provider = OpenAIResponsesProvider(settings, client=client)

    output = provider.generate(
        RenderedPrompt(
            variant_name="baseline",
            instructions="Be accurate.",
            input="Explain a DAG.",
        )
    )

    assert responses.request == {
        "model": "gpt-test",
        "instructions": "Be accurate.",
        "input": "Explain a DAG.",
    }
    assert output.response_id == "resp_test"
    assert output.text == "Test response"
    assert output.input_tokens == 4
