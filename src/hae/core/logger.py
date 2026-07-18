"""Central logging configuration for HAE."""

import json
import logging
import sys
from datetime import UTC, datetime
from typing import Final

from hae.config.settings import Config, get_config

_DEFAULT_LOGGER_NAME: Final[str] = "hae"
_TEXT_FORMAT: Final[str] = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"


class _JsonFormatter(logging.Formatter):
    """Format log records as compact JSON objects."""

    def format(self, record: logging.LogRecord) -> str:
        """Serialize a log record into a JSON string.

        Args:
            record: Standard-library log record to serialize.

        Returns:
            A one-line JSON log event.
        """
        event = {
            "timestamp": datetime.fromtimestamp(record.created, tz=UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        return json.dumps(event, default=str)


class Logger:
    """Configure and retrieve application loggers.

    This class centralizes process-level logging setup while allowing modules to
    request named standard-library loggers.
    """

    @classmethod
    def configure(cls, config: Config | None = None) -> None:
        """Configure the HAE root logger.

        Args:
            config: Optional validated configuration. The environment-backed
                configuration is used when omitted.
        """
        settings = config or get_config()
        logger = logging.getLogger(_DEFAULT_LOGGER_NAME)
        logger.setLevel(settings.log_level.upper())
        logger.propagate = False

        handler = logging.StreamHandler(sys.stdout)
        formatter: logging.Formatter
        if settings.log_format == "json":
            formatter = _JsonFormatter()
        else:
            formatter = logging.Formatter(_TEXT_FORMAT)
        handler.setFormatter(formatter)

        logger.handlers.clear()
        logger.addHandler(handler)

    @classmethod
    def get_logger(cls, name: str = _DEFAULT_LOGGER_NAME) -> logging.Logger:
        """Return a named standard-library logger.

        Args:
            name: Fully qualified logger name.

        Returns:
            A logger instance for the requested name.
        """
        return logging.getLogger(name)
