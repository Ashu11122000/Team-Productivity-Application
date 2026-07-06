"""
Application-wide rate limiting configuration.

This module configures SlowAPI for request rate limiting.

Responsibilities:
- Create the Limiter instance
- Configure client IP identification
- Register the Limiter with FastAPI
- Register rate limit exception handler
"""

from __future__ import annotations

from fastapi import FastAPI
from slowapi import Limiter
from slowapi.errors import RateLimitExceeded
from slowapi.extension import _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

from app.core.config import settings


# ---------------------------------------------------------------------
# Shared Limiter
# ---------------------------------------------------------------------

limiter = Limiter(
    key_func=get_remote_address,
    default_limits=[
        settings.RATE_LIMIT_DEFAULT,
    ],
)


# ---------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------

def setup_rate_limiter(
    app: FastAPI,
) -> None:
    """
    Configure SlowAPI for the FastAPI application.
    """

    app.state.limiter = limiter

    app.add_exception_handler(
        RateLimitExceeded,
        _rate_limit_exceeded_handler,
    )