from prompt_engineering.config import Settings


def test_settings_load_openai_values_from_dotenv(monkeypatch, tmp_path) -> None:
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_MODEL", raising=False)
    monkeypatch.delenv("OPENAI_BASEURL", raising=False)
    env_file = tmp_path / ".env"
    env_file.write_text(
        "OPENAI_API_KEY=test-secret\n"
        "OPENAI_MODEL=test-model\n"
        "OPENAI_BASEURL=https://gateway.example.com/v1\n"
    )

    settings = Settings(_env_file=env_file)

    assert settings.require_api_key() == "test-secret"
    assert settings.openai_model == "test-model"
    assert settings.openai_baseurl == "https://gateway.example.com/v1"


def test_default_model_is_gpt_5_6(monkeypatch) -> None:
    monkeypatch.delenv("OPENAI_MODEL", raising=False)

    settings = Settings(_env_file=None)

    assert settings.openai_model == "gpt-5.6"


def test_blank_openai_baseurl_is_normalized_to_none() -> None:
    settings = Settings(openai_baseurl="  ", _env_file=None)

    assert settings.openai_baseurl is None
