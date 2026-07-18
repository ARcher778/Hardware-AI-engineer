"""Validated environment-backed application settings."""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """Application configuration loaded from environment variables.

    Environment variables use the ``HAE_`` prefix. For example, ``HAE_LOG_LEVEL``
    configures :attr:`log_level`.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="HAE_",
        extra="ignore",
    )

    environment: Literal["development", "test", "staging", "production"] = "development"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    log_format: Literal["text", "json"] = "text"
    llm_model: str | None = None
    vector_store_url: str | None = None


@lru_cache(maxsize=1)
def get_config() -> Config:
    """Return the cached, validated application configuration.

    Returns:
        The current application configuration.
    """
    return Config()
