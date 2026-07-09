"""
Application-wide rate limiting configuration.

This module configures SlowAPI for request rate limiting.

Responsibilities:
- Configure the shared Limiter instance
- Identify clients correctly behind proxies
- Support Redis-backed rate limiting
- Register the Limiter with FastAPI
- Register custom rate limit exception handling
"""

from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from slowapi import Limiter
from slowapi.errors import RateLimitExceeded

from app.core.config import settings


# =============================================================================
# Client Identification
# =============================================================================

def get_client_ip(request: Request) -> str:
    """
    Return the best available client IP address.

    Supports reverse proxies such as:
    - Nginx
    - Traefik
    - Docker
    - Kubernetes
    """

    forwarded_for = request.headers.get("X-Forwarded-For")
    if forwarded_for:
        return forwarded_for.split(",")[0].strip()

    real_ip = request.headers.get("X-Real-IP")
    if real_ip:
        return real_ip.strip()

    if request.client:
        return request.client.host

    return "unknown"


# =============================================================================
# Shared Limiter
# =============================================================================

limiter_kwargs: dict = {
    "key_func": get_client_ip,
    "default_limits": [
        settings.RATE_LIMIT_DEFAULT,
    ],
    "headers_enabled": True,
}

# Enable Redis storage when configured.
if settings.ENABLE_REDIS:
    limiter_kwargs["storage_uri"] = settings.REDIS_URL

limiter = Limiter(**limiter_kwargs)


# =============================================================================
# Exception Handler
# =============================================================================

async def rate_limit_exceeded_handler(
    request: Request,
    exc: RateLimitExceeded,
) -> JSONResponse:
    """
    Return a standardized rate-limit response.
    """

    return JSONResponse(
        status_code=429,
        content={
            "success": False,
            "message": "Rate limit exceeded. Please try again later.",
            "status_code": 429,
            "path": request.url.path,
            "method": request.method,
            "errors": [],
        },
    )


# =============================================================================
# FastAPI Setup
# =============================================================================

def setup_rate_limiter(
    app: FastAPI,
) -> None:
    """
    Configure SlowAPI for the FastAPI application.
    """

    app.state.limiter = limiter

    app.add_exception_handler(
        RateLimitExceeded,
        rate_limit_exceeded_handler,
    )