"""
Cache-related constants.

This module defines cache keys, cache prefixes, TTL values,
and naming conventions used throughout the application.

Environment-specific cache configuration (Redis URL, Redis DB,
etc.) is loaded from app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Cache Prefixes
# =============================================================================

CACHE_PREFIX = "tpp"

USER_CACHE_PREFIX = "user"

PROFILE_CACHE_PREFIX = "profile"

SESSION_CACHE_PREFIX = "session"

TOKEN_CACHE_PREFIX = "token"

NOTE_CACHE_PREFIX = "note"

BOOK_CACHE_PREFIX = "book"

SEARCH_CACHE_PREFIX = "search"

EMAIL_CACHE_PREFIX = "email"

UPLOAD_CACHE_PREFIX = "upload"

RATE_LIMIT_CACHE_PREFIX = "rate_limit"

API_CACHE_PREFIX = "api"

CONFIG_CACHE_PREFIX = "config"

HEALTH_CACHE_PREFIX = "health"

# =============================================================================
# Cache Separators
# =============================================================================

CACHE_KEY_SEPARATOR = ":"

# =============================================================================
# Common Cache Keys
# =============================================================================

APP_CONFIG_KEY = "app_config"

SYSTEM_HEALTH_KEY = "system_health"

OPENAPI_CACHE_KEY = "openapi"

SETTINGS_CACHE_KEY = "settings"

# =============================================================================
# User Cache Keys
# =============================================================================

USER_BY_ID_KEY = "user:id"

USER_BY_EMAIL_KEY = "user:email"

USER_PROFILE_KEY = "user:profile"

USER_PREFERENCES_KEY = "user:preferences"

USER_SESSIONS_KEY = "user:sessions"

# =============================================================================
# Authentication Cache Keys
# =============================================================================

ACCESS_TOKEN_KEY = "auth:access"

REFRESH_TOKEN_KEY = "auth:refresh"

PASSWORD_RESET_KEY = "auth:password_reset"

EMAIL_VERIFICATION_KEY = "auth:email_verification"

OTP_KEY = "auth:otp"

FAILED_LOGIN_KEY = "auth:failed_login"

# =============================================================================
# Notes Cache Keys
# =============================================================================

NOTE_DETAILS_KEY = "note:details"

NOTE_LIST_KEY = "note:list"

NOTE_SEARCH_KEY = "note:search"

ARCHIVED_NOTES_KEY = "note:archived"

# =============================================================================
# Open Library Cache Keys
# =============================================================================

BOOK_SEARCH_KEY = "books:search"

BOOK_DETAILS_KEY = "books:details"

BOOK_AUTHOR_KEY = "books:author"

# =============================================================================
# File Upload Cache Keys
# =============================================================================

UPLOAD_METADATA_KEY = "upload:metadata"

UPLOAD_STATUS_KEY = "upload:status"

# =============================================================================
# Health & Monitoring
# =============================================================================

DATABASE_HEALTH_KEY = "health:database"

REDIS_HEALTH_KEY = "health:redis"

APPLICATION_HEALTH_KEY = "health:application"

# =============================================================================
# Default TTL Values (Seconds)
# =============================================================================

ONE_MINUTE = 60

FIVE_MINUTES = 300

TEN_MINUTES = 600

FIFTEEN_MINUTES = 900

THIRTY_MINUTES = 1800

ONE_HOUR = 3600

SIX_HOURS = 21600

TWELVE_HOURS = 43200

ONE_DAY = 86400

ONE_WEEK = 604800

# =============================================================================
# Cache TTL Configuration
# =============================================================================

DEFAULT_CACHE_TTL = ONE_HOUR

SHORT_CACHE_TTL = FIVE_MINUTES

MEDIUM_CACHE_TTL = THIRTY_MINUTES

LONG_CACHE_TTL = ONE_DAY

# =============================================================================
# Feature Cache TTL
# =============================================================================

USER_CACHE_TTL = THIRTY_MINUTES

PROFILE_CACHE_TTL = ONE_HOUR

SESSION_CACHE_TTL = ONE_DAY

BOOK_CACHE_TTL = TWELVE_HOURS

SEARCH_CACHE_TTL = TEN_MINUTES

NOTE_CACHE_TTL = FIFTEEN_MINUTES

HEALTH_CACHE_TTL = ONE_MINUTE

OPENAPI_CACHE_TTL = ONE_DAY

# =============================================================================
# Cache Status
# =============================================================================

CACHE_HIT = "hit"

CACHE_MISS = "miss"

CACHE_EXPIRED = "expired"

CACHE_INVALIDATED = "invalidated"

# =============================================================================
# Cache Operations
# =============================================================================

CACHE_GET = "get"

CACHE_SET = "set"

CACHE_DELETE = "delete"

CACHE_EXISTS = "exists"

CACHE_CLEAR = "clear"

CACHE_REFRESH = "refresh"

# =============================================================================
# Cache Backend Types
# =============================================================================

BACKEND_MEMORY = "memory"

BACKEND_REDIS = "redis"

# =============================================================================
# Redis Namespaces
# =============================================================================

REDIS_DEFAULT_NAMESPACE = "default"

REDIS_RATE_LIMIT_NAMESPACE = "rate_limit"

REDIS_SESSION_NAMESPACE = "session"

REDIS_CACHE_NAMESPACE = "cache"

REDIS_QUEUE_NAMESPACE = "queue"

# =============================================================================
# Serialization Formats
# =============================================================================

SERIALIZER_JSON = "json"

SERIALIZER_PICKLE = "pickle"

SERIALIZER_MSGPACK = "msgpack"