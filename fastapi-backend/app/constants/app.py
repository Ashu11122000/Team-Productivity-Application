"""
Application-wide constants for the Team Productivity Platform.

This module contains reusable application constants that are independent
of environment configuration.

Environment-specific values such as APP_NAME, APP_VERSION, HOST, PORT,
etc. are loaded from app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Application Information
# =============================================================================

APPLICATION_SLUG = "team-productivity-platform"

DEFAULT_TIMEZONE = "UTC"

DEFAULT_ENCODING = "utf-8"

DEFAULT_LOCALE = "en"

# =============================================================================
# Application Directories
# =============================================================================

LOGS_DIRECTORY = "logs"

UPLOADS_DIRECTORY = "uploads"

TEMP_DIRECTORY = "temp"

STATIC_DIRECTORY = "static"

MEDIA_DIRECTORY = "media"

# =============================================================================
# API Defaults
# =============================================================================

DEFAULT_API_VERSION = "v1"

DEFAULT_RESPONSE_MESSAGE = "Success"

DEFAULT_ERROR_MESSAGE = "Something went wrong."

# =============================================================================
# Pagination Defaults
# =============================================================================

DEFAULT_PAGE_NUMBER = 1

DEFAULT_PAGE_SIZE = 10

# =============================================================================
# Sorting
# =============================================================================

DEFAULT_SORT_FIELD = "created_at"

DEFAULT_SORT_ORDER = "desc"

SORT_ASCENDING = "asc"

SORT_DESCENDING = "desc"

# =============================================================================
# Date & Time Formats
# =============================================================================

ISO_DATE_FORMAT = "%Y-%m-%d"

ISO_TIME_FORMAT = "%H:%M:%S"

ISO_DATETIME_FORMAT = "%Y-%m-%dT%H:%M:%S%z"

DISPLAY_DATE_FORMAT = "%d-%m-%Y"

DISPLAY_DATETIME_FORMAT = "%d-%m-%Y %H:%M"

# =============================================================================
# Boolean Flags
# =============================================================================

ENABLED = "enabled"

DISABLED = "disabled"

ACTIVE = "active"

INACTIVE = "inactive"

# =============================================================================
# Status Values
# =============================================================================

STATUS_SUCCESS = "success"

STATUS_FAILED = "failed"

STATUS_ERROR = "error"

STATUS_WARNING = "warning"

STATUS_PENDING = "pending"

# =============================================================================
# Database Defaults
# =============================================================================

CREATED_AT_FIELD = "created_at"

UPDATED_AT_FIELD = "updated_at"

DELETED_AT_FIELD = "deleted_at"

IS_ACTIVE_FIELD = "is_active"

IS_ARCHIVED_FIELD = "is_archived"

# =============================================================================
# Request Context Keys
# =============================================================================

REQUEST_ID_KEY = "request_id"

USER_ID_KEY = "user_id"

CURRENT_USER_KEY = "current_user"

CORRELATION_ID_KEY = "correlation_id"

# =============================================================================
# Cache Keys
# =============================================================================

APP_CACHE_PREFIX = "app"

CONFIG_CACHE_KEY = "config"

HEALTH_CACHE_KEY = "health"

# =============================================================================
# Health Status
# =============================================================================

HEALTHY = "healthy"

UNHEALTHY = "unhealthy"

READY = "ready"

NOT_READY = "not_ready"

# =============================================================================
# Environment Names
# =============================================================================

DEVELOPMENT = "development"

TESTING = "testing"

STAGING = "staging"

PRODUCTION = "production"

# =============================================================================
# Supported Content Types
# =============================================================================

JSON_CONTENT_TYPE = "application/json"

TEXT_CONTENT_TYPE = "text/plain"

HTML_CONTENT_TYPE = "text/html"

MULTIPART_CONTENT_TYPE = "multipart/form-data"

# =============================================================================
# Common Separators
# =============================================================================

COMMA = ","

COLON = ":"

SEMICOLON = ";"

PIPE = "|"

UNDERSCORE = "_"

HYPHEN = "-"

FORWARD_SLASH = "/"

BACKWARD_SLASH = "\\"

DOT = "."

SPACE = " "

EMPTY_STRING = ""

# =============================================================================
# Common Limits
# =============================================================================

MAX_BULK_OPERATION_SIZE = 100

DEFAULT_TIMEOUT_SECONDS = 30

MAX_RETRY_ATTEMPTS = 3

DEFAULT_BATCH_SIZE = 100