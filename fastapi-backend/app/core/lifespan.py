"""
Application lifespan management.

This module manages the complete lifecycle of the FastAPI application.

Responsibilities:
- Execute startup tasks
- Execute shutdown tasks
- Log application lifecycle events
- Provide a FastAPI lifespan context manager
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.logging import get_logger
from app.core.shutdown import shutdown
from app.core.startup import startup

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(
    app: FastAPI,
) -> AsyncIterator[None]:
    """
    FastAPI application lifespan.

    Startup tasks are executed before the application begins
    serving requests.

    Shutdown tasks are executed after the application stops
    accepting requests.
    """

    logger.info("Starting application...")

    await startup()

    try:
        yield

    finally:
        logger.info("Shutting down application...")

        await shutdown()

        logger.info("Application shutdown completed.")