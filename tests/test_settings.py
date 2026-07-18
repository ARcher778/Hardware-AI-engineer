"""Tests for application configuration."""

from hae.config.settings import Config


def test_config_uses_defaults() -> None:
    """Config supplies safe local-development defaults."""
    config = Config(_env_file=None)

    assert config.environment == "development"
    assert config.log_level == "INFO"
    assert config.log_format == "text"
