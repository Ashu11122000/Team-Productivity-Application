"""
Constants package for the Team Productivity Platform.

This package centralizes reusable constants shared across the FastAPI
backend. Each module focuses on a specific domain to keep the codebase
organized and maintainable.

Example:
    from app.constants import auth, errors, messages

    token_type = auth.ACCESS_TOKEN
    error_code = errors.USER_NOT_FOUND
    message = messages.LOGIN_SUCCESS
"""

from __future__ import annotations

from . import api
from . import app
from . import auth
from . import cache
from . import celery
from . import database
from . import email
from . import errors
from . import feature_flags
from . import file_upload
from . import headers
from . import http
from . import logging
from . import messages
from . import mime_types
from . import notes
from . import open_library
from . import pagination
from . import permissions
from . import redis
from . import regex
from . import roles
from . import search
from . import security
from . import timezone
from . import validation

__all__ = [
    "api",
    "app",
    "auth",
    "cache",
    "celery",
    "database",
    "email",
    "errors",
    "feature_flags",
    "file_upload",
    "headers",
    "http",
    "logging",
    "messages",
    "mime_types",
    "notes",
    "open_library",
    "pagination",
    "permissions",
    "redis",
    "regex",
    "roles",
    "search",
    "security",
    "timezone",
    "validation",
]