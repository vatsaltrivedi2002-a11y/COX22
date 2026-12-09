"""Runtime configuration loaded from environment variables."""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="COX22_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "COX22"
    environment: Literal["development", "test", "production"] = "development"
    backend: Literal["mock", "openai-compatible"] = "mock"
    upstream_base_url: str = "http://127.0.0.1:8001/v1"
    upstream_api_key: str | None = None
    request_timeout_seconds: float = Field(default=60.0, gt=0, le=600)
    mock_model_id: str = "cox22-mock"


@lru_cache

def get_settings() -> Settings:
    """Return cached settings for the current process."""
    return Settings()
