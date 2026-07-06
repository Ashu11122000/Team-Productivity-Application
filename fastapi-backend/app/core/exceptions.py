"""
Global exception handlers for the Team Productivity Platform.

Responsibilities:
- Handle HTTP exceptions
- Handle request validation errors
- Handle database exceptions
- Handle unexpected exceptions
- Return consistent JSON responses
"""

from __future__ import annotations

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.logging import get_logger

logger = get_logger(__name__)


def error_response(
    *,
    message: str,
    status_code: int,
    errors: list | None = None,
) -> JSONResponse:
    """
    Create a standardized error response.
    """

    return JSONResponse(
        status_code=status_code,
        content={
            "success": False,
            "message": message,
            "errors": errors or [],
        },
    )


async def http_exception_handler(
    request: Request,
    exc: HTTPException,
) -> JSONResponse:
    """
    Handle FastAPI HTTP exceptions.
    """

    logger.warning(
        "HTTP %s | %s | %s",
        exc.status_code,
        request.method,
        request.url.path,
    )

    return error_response(
        message=exc.detail,
        status_code=exc.status_code,
    )


async def starlette_http_exception_handler(
    request: Request,
    exc: StarletteHTTPException,
) -> JSONResponse:
    """
    Handle Starlette HTTP exceptions.
    """

    logger.warning(
        "Starlette HTTP %s | %s | %s",
        exc.status_code,
        request.method,
        request.url.path,
    )

    return error_response(
        message=str(exc.detail),
        status_code=exc.status_code,
    )


async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    """
    Handle request validation errors.
    """

    logger.warning(
        "Validation error | %s | %s",
        request.method,
        request.url.path,
    )

    return error_response(
        message="Validation error.",
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        errors=exc.errors(),
    )


async def database_exception_handler(
    request: Request,
    exc: SQLAlchemyError,
) -> JSONResponse:
    """
    Handle SQLAlchemy database errors.
    """

    logger.exception(
        "Database error | %s | %s",
        request.method,
        request.url.path,
    )

    return error_response(
        message="A database error occurred.",
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )


async def unhandled_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """
    Handle unexpected exceptions.
    """

    logger.exception(
        "Unhandled exception | %s | %s",
        request.method,
        request.url.path,
    )

    return error_response(
        message="Internal server error.",
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )


def register_exception_handlers(
    app: FastAPI,
) -> None:
    """
    Register all application exception handlers.
    """

    app.add_exception_handler(
        HTTPException,
        http_exception_handler,
    )

    app.add_exception_handler(
        StarletteHTTPException,
        starlette_http_exception_handler,
    )

    app.add_exception_handler(
        RequestValidationError,
        validation_exception_handler,
    )

    app.add_exception_handler(
        SQLAlchemyError,
        database_exception_handler,
    )

    app.add_exception_handler(
        Exception,
        unhandled_exception_handler,
    )