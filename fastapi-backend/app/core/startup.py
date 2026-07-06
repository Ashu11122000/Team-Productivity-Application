"""
Application startup tasks.

This module contains startup routines executed when the FastAPI
application starts.

Responsibilities:
- Configure logging
- Verify database connectivity
- Verify Redis connectivity
- Create upload directory
- Log enabled services
"""

from pathlib import Path

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings
from app.core.logging import get_logger
from app.db.session import engine

logger = get_logger(__name__)


async def startup() -> None:
    """
    Execute all startup tasks.
    """

    logger.info("=" * 60)
    logger.info("%s", settings.APP_NAME)
    logger.info("Version      : %s", settings.APP_VERSION)
    logger.info("Environment  : %s", settings.APP_ENV)
    logger.info("=" * 60)

    await create_upload_directory()

    await check_database()

    if settings.ENABLE_REDIS:
        await check_redis()

    log_enabled_services()

    logger.info("Application startup completed successfully.")


async def create_upload_directory() -> None:
    """
    Create the upload directory if it does not already exist.
    """

    upload_path = Path(settings.upload_path)

    upload_path.mkdir(
        parents=True,
        exist_ok=True,
    )

    logger.info(
        "Upload directory ready: %s",
        upload_path,
    )


async def check_database() -> None:
    """
    Verify that the database is reachable.
    """

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        logger.info("Database connection established.")

    except SQLAlchemyError:
        logger.exception("Database connection failed.")
        raise


async def check_redis() -> None:
    """
    Placeholder Redis connectivity check.

    Replace with an actual Redis ping once the Redis client
    is implemented.
    """

    logger.info(
        "Redis is enabled (%s). Connectivity check will be added later.",
        settings.REDIS_URL,
    )


def log_enabled_services() -> None:
    """
    Log all enabled optional services.
    """

    logger.info("Enabled services:")

    logger.info(
        "Email      : %s",
        settings.ENABLE_EMAIL,
    )

    logger.info(
        "Redis      : %s",
        settings.ENABLE_REDIS,
    )

    logger.info(
        "Celery     : %s",
        settings.ENABLE_CELERY,
    )

    logger.info(
        "MinIO      : %s",
        settings.ENABLE_MINIO,
    )

    logger.info(
        "AWS S3     : %s",
        settings.ENABLE_S3,
    )

    logger.info(
        "OpenLibrary: %s",
        settings.OPEN_LIBRARY_BASE_URL,
    )