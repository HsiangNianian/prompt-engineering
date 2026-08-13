"""Environment-backed application configuration."""

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class MissingAPIKeyError(RuntimeError):
    """Raised when an online experiment is started without an API key."""


class Settings(BaseSettings):
    """Settings loaded from process environment variables and ``.env``."""

    openai_api_key: SecretStr | None = Field(default=None, validation_alias="OPENAI_API_KEY")
    openai_model: str = Field(default="gpt-5.6", validation_alias="OPENAI_MODEL")
    openai_baseurl: str | None = Field(default=None, validation_alias="OPENAI_BASEURL")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        populate_by_name=True,
    )

    @field_validator("openai_baseurl", mode="before")
    @classmethod
    def normalize_openai_baseurl(cls, value: object) -> object:
        """Treat an empty endpoint override as an absent override."""

        if isinstance(value, str):
            return value.strip() or None
        return value

    def require_api_key(self) -> str:
        """Return the API key or raise an actionable configuration error."""

        if self.openai_api_key is None or not self.openai_api_key.get_secret_value().strip():
            raise MissingAPIKeyError(
                "OPENAI_API_KEY is required for `prompt-engineering run`; "
                "copy .env.example to .env and set the key."
            )
        return self.openai_api_key.get_secret_value()
