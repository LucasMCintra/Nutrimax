from functools import lru_cache

from pydantic import AliasChoices, Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import make_url


_UNSUPPORTED_POSTGRES_QUERY_PARAMS = ("pgbouncer",)


class Settings(BaseSettings):
    app_name: str = "Nutrimax API"
    app_version: str = "0.1.0"
    environment: str = "development"
    database_url: str = Field(
        default="postgresql://postgres:postgres@localhost:5432/nutrimax",
        validation_alias=AliasChoices(
            "DATABASE_URL",
            "POSTGRES_URL_NON_POOLING",
            "POSTGRES_URL",
            "POSTGRES_PRISMA_URL",
        ),
    )
    api_v1_prefix: str = "/api/v1"
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"
    cors_origin_regex: str = (
        r"^https?://(localhost|127\.0\.0\.1|192\.168\.\d{1,3}\.\d{1,3})(:\d+)?$"
    )
    jwt_secret_key: str = "dev-change-this-in-production"
    access_token_expire_minutes: int = 30
    upload_dir: str = "uploads/meals"
    google_ai_studio_api_key: str | None = None
    gemini_api_key: str | None = None
    gemini_model: str = "gemini-3.5-flash"
    gemini_api_url: str = "https://generativelanguage.googleapis.com/v1beta/models"
    gemini_timeout_seconds: float = 120.0
    gemini_max_retries: int = 0
    gemini_retry_backoff_seconds: float = 2.0
    max_image_size_bytes: int = 5 * 1024 * 1024
    max_image_dimension: int = 1920
    thumbnail_dimension: int = 250
    max_uploads_per_user: int = 50

    @field_validator("database_url", mode="before")
    @classmethod
    def normalize_database_url(cls, value: str) -> str:
        if not isinstance(value, str):
            return value
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
            value = value[1:-1].strip()
        if value.startswith("postgres://"):
            value = value.replace("postgres://", "postgresql://", 1)

        parsed = make_url(value)
        if parsed.get_backend_name() in {"postgres", "postgresql"}:
            parsed = parsed.difference_update_query(_UNSUPPORTED_POSTGRES_QUERY_PARAMS)
            return parsed.render_as_string(hide_password=False)
        return value

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
