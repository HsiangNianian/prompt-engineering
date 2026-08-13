from prompt_engineering.config import Settings


def test_settings_load_openai_values_from_dotenv(tmp_path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text("OPENAI_API_KEY=test-secret\nOPENAI_MODEL=test-model\n")

    settings = Settings(_env_file=env_file)

    assert settings.require_api_key() == "test-secret"
    assert settings.openai_model == "test-model"


def test_default_model_is_gpt_5_6(monkeypatch) -> None:
    monkeypatch.delenv("OPENAI_MODEL", raising=False)

    settings = Settings(_env_file=None)

    assert settings.openai_model == "gpt-5.6"
