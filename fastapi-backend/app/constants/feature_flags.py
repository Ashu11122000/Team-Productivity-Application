"""
Feature flag constants.

This module defines feature flag names used throughout the
Team Productivity Platform.

Actual feature flag values (True/False) are loaded from
app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Core Features
# =============================================================================

EMAIL = "email"

REDIS = "redis"

CELERY = "celery"

CACHE = "cache"

DATABASE = "database"

# =============================================================================
# Storage Features
# =============================================================================

LOCAL_STORAGE = "local_storage"

MINIO = "minio"

AWS_S3 = "aws_s3"

FILE_UPLOAD = "file_upload"

IMAGE_UPLOAD = "image_upload"

DOCUMENT_UPLOAD = "document_upload"

# =============================================================================
# Authentication Features
# =============================================================================

REGISTRATION = "registration"

LOGIN = "login"

JWT_AUTH = "jwt_auth"

REFRESH_TOKEN = "refresh_token"

EMAIL_VERIFICATION = "email_verification"

PASSWORD_RESET = "password_reset"

SOCIAL_LOGIN = "social_login"

GOOGLE_LOGIN = "google_login"

USER_SESSIONS = "user_sessions"

# =============================================================================
# User Features
# =============================================================================

USER_PROFILE = "user_profile"

USER_PREFERENCES = "user_preferences"

ACCOUNT_DELETION = "account_deletion"

# =============================================================================
# Notes Features
# =============================================================================

NOTES = "notes"

NOTE_ARCHIVE = "note_archive"

NOTE_SEARCH = "note_search"

NOTE_CONVERSION = "note_conversion"

RICH_TEXT_EDITOR = "rich_text_editor"

MARKDOWN_SUPPORT = "markdown_support"

# =============================================================================
# Open Library
# =============================================================================

OPEN_LIBRARY = "open_library"

BOOK_SEARCH = "book_search"

BOOK_DETAILS = "book_details"

# =============================================================================
# Search
# =============================================================================

GLOBAL_SEARCH = "global_search"

FUZZY_SEARCH = "fuzzy_search"

# =============================================================================
# Notifications
# =============================================================================

EMAIL_NOTIFICATIONS = "email_notifications"

IN_APP_NOTIFICATIONS = "in_app_notifications"

PUSH_NOTIFICATIONS = "push_notifications"

# =============================================================================
# Background Processing
# =============================================================================

BACKGROUND_TASKS = "background_tasks"

SCHEDULED_TASKS = "scheduled_tasks"

QUEUE_PROCESSING = "queue_processing"

# =============================================================================
# API Features
# =============================================================================

OPENAPI = "openapi"

SWAGGER = "swagger"

REDOC = "redoc"

HEALTH_CHECK = "health_check"

RATE_LIMITING = "rate_limiting"

# =============================================================================
# Monitoring
# =============================================================================

REQUEST_LOGGING = "request_logging"

AUDIT_LOGGING = "audit_logging"

PERFORMANCE_MONITORING = "performance_monitoring"

# =============================================================================
# Cache
# =============================================================================

API_CACHE = "api_cache"

USER_CACHE = "user_cache"

BOOK_CACHE = "book_cache"

SEARCH_CACHE = "search_cache"

# =============================================================================
# Future AI Features
# =============================================================================

AI_ASSISTANT = "ai_assistant"

AI_NOTE_SUMMARY = "ai_note_summary"

AI_SEARCH = "ai_search"

OCR = "ocr"

# =============================================================================
# Future Enterprise Features
# =============================================================================

MULTI_TENANCY = "multi_tenancy"

API_KEYS = "api_keys"

WEBHOOKS = "webhooks"

# =============================================================================
# Development Features
# =============================================================================

DEBUG_TOOLBAR = "debug_toolbar"

MOCK_SERVICES = "mock_services"

SEED_DATA = "seed_data"

TEST_MODE = "test_mode"

# =============================================================================
# Feature Groups
# =============================================================================

CORE_FEATURES = (
    EMAIL,
    REDIS,
    CELERY,
    DATABASE,
    CACHE,
)

AUTHENTICATION_FEATURES = (
    REGISTRATION,
    LOGIN,
    JWT_AUTH,
    REFRESH_TOKEN,
    EMAIL_VERIFICATION,
    PASSWORD_RESET,
)

NOTES_FEATURES = (
    NOTES,
    NOTE_ARCHIVE,
    NOTE_SEARCH,
    NOTE_CONVERSION,
    RICH_TEXT_EDITOR,
    MARKDOWN_SUPPORT,
)

STORAGE_FEATURES = (
    LOCAL_STORAGE,
    FILE_UPLOAD,
    IMAGE_UPLOAD,
    DOCUMENT_UPLOAD,
    MINIO,
    AWS_S3,
)

SEARCH_FEATURES = (
    GLOBAL_SEARCH,
    FUZZY_SEARCH,
)

MONITORING_FEATURES = (
    REQUEST_LOGGING,
    AUDIT_LOGGING,
    PERFORMANCE_MONITORING,
)