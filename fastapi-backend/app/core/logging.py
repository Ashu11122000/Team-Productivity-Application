"""
Centralized logging configuration for the Team Productivity Platform.

This module configures application logging and provides a reusable logger
throughout the FastAPI backend.

Features:
- Console logging
- File logging
- Configurable log level
- JSON or plain-text formatting
- Automatic log directory creation
"""

from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from app.core.config import settings


class JsonFormatter(logging.Formatter):
    """
    JSON log formatter.
    """

    def format(self, record: logging.LogRecord) -> str:
        log_record: dict[str, Any] = {
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        if record.exc_info:
            log_record["exception"] = self.formatException(
                record.exc_info
            )

        return json.dumps(log_record)


class StandardFormatter(logging.Formatter):
    """
    Human-readable formatter for development.
    """

    def __init__(self) -> None:
        super().__init__(
            fmt=(
                "%(asctime)s | "
                "%(levelname)-8s | "
                "%(name)s | "
                "%(module)s:%(lineno)d | "
                "%(message)s"
            ),
            datefmt="%Y-%m-%d %H:%M:%S",
        )


def _get_formatter() -> logging.Formatter:
    """
    Return the formatter configured in settings.
    """

    if settings.LOG_JSON:
        return JsonFormatter()

    return StandardFormatter()


def _create_console_handler() -> logging.StreamHandler:
    """
    Create console log handler.
    """

    handler = logging.StreamHandler()
    handler.setFormatter(_get_formatter())

    return handler


def _create_file_handler() -> logging.FileHandler:
    """
    Create file log handler.
    """

    log_file = Path(settings.LOG_FILE)

    log_file.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    handler = logging.FileHandler(
        filename=log_file,
        encoding="utf-8",
    )

    handler.setFormatter(_get_formatter())

    return handler


def configure_logging() -> None:
    """
    Configure application-wide logging.

    Safe to call multiple times.
    """

    root_logger = logging.getLogger()

    if root_logger.handlers:
        return

    root_logger.setLevel(settings.LOG_LEVEL.upper())

    root_logger.addHandler(
        _create_console_handler()
    )

    root_logger.addHandler(
        _create_file_handler()
    )

    logging.captureWarnings(True)


def get_logger(
    name: str,
) -> logging.Logger:
    """
    Return a configured logger.

    Example:
        logger = get_logger(__name__)
    """

    configure_logging()

    return logging.getLogger(name)


# Configure logging immediately when imported.
configure_logging()

# Default application logger.
logger = get_logger("app")