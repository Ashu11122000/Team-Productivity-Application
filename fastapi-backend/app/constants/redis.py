"""
Redis-related constants.

This module centralizes Redis key prefixes, namespaces, channels,
distributed locks, and cache naming conventions used throughout the
Team Productivity Platform.

Redis connection settings (REDIS_HOST, REDIS_PORT, REDIS_URL, etc.)
are loaded from app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Namespace Separator
# =============================================================================

SEPARATOR = ":"

# =============================================================================
# Redis Namespaces
# =============================================================================

CACHE_NAMESPACE = "cache"

SESSION_NAMESPACE = "session"

AUTH_NAMESPACE = "auth"

USER_NAMESPACE = "user"

NOTE_NAMESPACE = "note"

BOOK_NAMESPACE = "book"

EMAIL_NAMESPACE = "email"

UPLOAD_NAMESPACE = "upload"

SEARCH_NAMESPACE = "search"

RATE_LIMIT_NAMESPACE = "rate_limit"

TASK_NAMESPACE = "task"

SYSTEM_NAMESPACE = "system"

# =============================================================================
# Cache Keys
# =============================================================================

CACHE_PREFIX = "cache"

CONFIG_CACHE = "config"

HEALTH_CACHE = "health"

OPENAPI_CACHE = "openapi"

SEARCH_CACHE = "search"

# =============================================================================
# User Keys
# =============================================================================

USER_BY_ID = "user:id"

USER_BY_EMAIL = "user:email"

USER_PROFILE = "user:profile"

USER_PREFERENCES = "user:preferences"

# =============================================================================
# Session Keys
# =============================================================================

SESSION = "session"

ACTIVE_SESSIONS = "active_sessions"

USER_SESSION = "user_session"

REFRESH_SESSION = "refresh_session"

# =============================================================================
# Authentication Keys
# =============================================================================

ACCESS_TOKEN = "access_token"

REFRESH_TOKEN = "refresh_token"

PASSWORD_RESET = "password_reset"

EMAIL_VERIFICATION = "email_verification"

FAILED_LOGIN = "failed_login"

OTP = "otp"

# =============================================================================
# Notes Keys
# =============================================================================

NOTE = "note"

NOTE_SEARCH = "note_search"

NOTE_LIST = "note_list"

ARCHIVED_NOTES = "archived_notes"

# =============================================================================
# Book Keys
# =============================================================================

BOOK = "book"

BOOK_SEARCH = "book_search"

BOOK_AUTHOR = "book_author"

# =============================================================================
# Upload Keys
# =============================================================================

UPLOAD = "upload"

UPLOAD_STATUS = "upload_status"

UPLOAD_METADATA = "upload_metadata"

# =============================================================================
# Rate Limiting
# =============================================================================

RATE_LIMIT = "rate_limit"

LOGIN_RATE_LIMIT = "login_rate_limit"

REGISTER_RATE_LIMIT = "register_rate_limit"

PASSWORD_RESET_RATE_LIMIT = "password_reset_rate_limit"

API_RATE_LIMIT = "api_rate_limit"

# =============================================================================
# Distributed Locks
# =============================================================================

LOCK = "lock"

USER_LOCK = "user_lock"

NOTE_LOCK = "note_lock"

UPLOAD_LOCK = "upload_lock"

EMAIL_LOCK = "email_lock"

CACHE_LOCK = "cache_lock"

# =============================================================================
# Pub/Sub Channels
# =============================================================================

EMAIL_CHANNEL = "email"

NOTIFICATION_CHANNEL = "notification"

SEARCH_CHANNEL = "search"

UPLOAD_CHANNEL = "upload"

CACHE_CHANNEL = "cache"

SYSTEM_CHANNEL = "system"

# =============================================================================
# Queue Keys
# =============================================================================

DEFAULT_QUEUE = "default"

EMAIL_QUEUE = "email"

SEARCH_QUEUE = "search"

UPLOAD_QUEUE = "upload"

BACKGROUND_QUEUE = "background"

# =============================================================================
# Worker Status
# =============================================================================

WORKER_ONLINE = "online"

WORKER_OFFLINE = "offline"

WORKER_BUSY = "busy"

WORKER_IDLE = "idle"

# =============================================================================
# Redis Data Types
# =============================================================================

STRING = "string"

HASH = "hash"

LIST = "list"

SET = "set"

SORTED_SET = "zset"

STREAM = "stream"

# =============================================================================
# Expiration Groups
# =============================================================================

SHORT_TTL = "short"

MEDIUM_TTL = "medium"

LONG_TTL = "long"

PERMANENT = "permanent"

# =============================================================================
# Health Check
# =============================================================================

PING = "PING"

PONG = "PONG"

# =============================================================================
# Common Metadata Keys
# =============================================================================

KEY = "key"

VALUE = "value"

TTL = "ttl"

CREATED_AT = "created_at"

UPDATED_AT = "updated_at"

EXPIRES_AT = "expires_at"

OWNER = "owner"

VERSION = "version"

# =============================================================================
# Lua Scripts (Future)
# =============================================================================

RATE_LIMIT_SCRIPT = "rate_limit"

LOCK_SCRIPT = "distributed_lock"

CACHE_INVALIDATION_SCRIPT = "cache_invalidation"

# =============================================================================
# Event Names
# =============================================================================

CACHE_INVALIDATED = "cache_invalidated"

SESSION_CREATED = "session_created"

SESSION_EXPIRED = "session_expired"

TOKEN_REVOKED = "token_revoked"

USER_LOGGED_IN = "user_logged_in"

USER_LOGGED_OUT = "user_logged_out"

UPLOAD_COMPLETED = "upload_completed"

EMAIL_SENT = "email_sent"