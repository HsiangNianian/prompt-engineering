from types import SimpleNamespace

from openai import OpenAI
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


def test_provider_constructs_real_client_with_custom_baseurl() -> None:
    settings = Settings(
        openai_api_key=SecretStr("unused-test-key"),
        openai_baseurl="https://gateway.example.com/v1",
        _env_file=None,
    )

    provider = OpenAIResponsesProvider(settings)

    assert str(provider._client.base_url) == "https://gateway.example.com/v1/"


def test_provider_keeps_sdk_default_baseurl_when_unset(monkeypatch) -> None:
    monkeypatch.delenv("OPENAI_BASEURL", raising=False)
    monkeypatch.delenv("OPENAI_BASE_URL", raising=False)
    settings = Settings(
        openai_api_key=SecretStr("unused-test-key"),
        _env_file=None,
    )

    provider = OpenAIResponsesProvider(settings)
    sdk_default_client = OpenAI(api_key="unused-test-key")

    assert provider._client.base_url == sdk_default_client.base_url
