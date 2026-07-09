"""
Celery-related constants.

This module centralizes queue names, task names, routing keys,
priorities, retry settings, task states, and scheduling constants.

Celery application configuration (broker URL, result backend, etc.)
is loaded from app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Queue Names
# =============================================================================

DEFAULT_QUEUE = "default"

EMAIL_QUEUE = "email"

NOTIFICATION_QUEUE = "notification"

FILE_QUEUE = "file"

SEARCH_QUEUE = "search"

AI_QUEUE = "ai"

REPORT_QUEUE = "report"

MAINTENANCE_QUEUE = "maintenance"

# =============================================================================
# Exchange Names
# =============================================================================

DEFAULT_EXCHANGE = "default"

EMAIL_EXCHANGE = "email"

NOTIFICATION_EXCHANGE = "notification"

FILE_EXCHANGE = "file"

SEARCH_EXCHANGE = "search"

# =============================================================================
# Routing Keys
# =============================================================================

DEFAULT_ROUTING_KEY = "default"

EMAIL_ROUTING_KEY = "email"

NOTIFICATION_ROUTING_KEY = "notification"

FILE_ROUTING_KEY = "file"

SEARCH_ROUTING_KEY = "search"

# =============================================================================
# Task Names
# =============================================================================

TASK_SEND_EMAIL = "send_email"

TASK_SEND_VERIFICATION_EMAIL = "send_verification_email"

TASK_SEND_PASSWORD_RESET_EMAIL = "send_password_reset_email"

TASK_SEND_NOTIFICATION = "send_notification"

TASK_CLEANUP_FILES = "cleanup_files"

TASK_CLEANUP_EXPIRED_TOKENS = "cleanup_expired_tokens"

TASK_CLEANUP_SESSIONS = "cleanup_sessions"

TASK_REFRESH_CACHE = "refresh_cache"

TASK_INDEX_SEARCH = "index_search"

TASK_GENERATE_REPORT = "generate_report"

TASK_PROCESS_UPLOAD = "process_upload"

TASK_PROCESS_IMAGE = "process_image"

TASK_SYNC_OPEN_LIBRARY = "sync_open_library"

TASK_AI_NOTE_SUMMARY = "ai_note_summary"

TASK_AI_PRODUCTIVITY_ASSISTANT = "ai_productivity_assistant"

# =============================================================================
# Task Priorities
# =============================================================================

LOW_PRIORITY = 0

NORMAL_PRIORITY = 5

HIGH_PRIORITY = 8

CRITICAL_PRIORITY = 10

# =============================================================================
# Retry Configuration
# =============================================================================

DEFAULT_MAX_RETRIES = 3

EMAIL_MAX_RETRIES = 5

FILE_MAX_RETRIES = 3

AI_MAX_RETRIES = 2

DEFAULT_RETRY_DELAY = 60

EXPONENTIAL_BACKOFF = True

RETRY_JITTER = True

# =============================================================================
# Task Time Limits (Seconds)
# =============================================================================

SOFT_TIME_LIMIT = 300

HARD_TIME_LIMIT = 600

EMAIL_TIME_LIMIT = 120

FILE_PROCESSING_TIME_LIMIT = 900

AI_TIME_LIMIT = 1800

# =============================================================================
# Task States
# =============================================================================

STATE_PENDING = "PENDING"

STATE_RECEIVED = "RECEIVED"

STATE_STARTED = "STARTED"

STATE_RETRY = "RETRY"

STATE_SUCCESS = "SUCCESS"

STATE_FAILURE = "FAILURE"

STATE_REVOKED = "REVOKED"

# =============================================================================
# Beat Schedule Names
# =============================================================================

BEAT_CLEANUP = "cleanup"

BEAT_CACHE_REFRESH = "cache_refresh"

BEAT_DAILY_REPORT = "daily_report"

BEAT_WEEKLY_REPORT = "weekly_report"

BEAT_SYNC_BOOKS = "sync_books"

# =============================================================================
# Schedule Intervals
# =============================================================================

EVERY_MINUTE = "*/1 * * * *"

EVERY_FIVE_MINUTES = "*/5 * * * *"

EVERY_TEN_MINUTES = "*/10 * * * *"

EVERY_THIRTY_MINUTES = "*/30 * * * *"

EVERY_HOUR = "0 * * * *"

EVERY_DAY_AT_MIDNIGHT = "0 0 * * *"

EVERY_SUNDAY = "0 0 * * 0"

# =============================================================================
# Result Status
# =============================================================================

RESULT_SUCCESS = "success"

RESULT_FAILED = "failed"

RESULT_SKIPPED = "skipped"

RESULT_RETRYING = "retrying"

# =============================================================================
# Worker Names
# =============================================================================

DEFAULT_WORKER = "default_worker"

EMAIL_WORKER = "email_worker"

FILE_WORKER = "file_worker"

AI_WORKER = "ai_worker"

SEARCH_WORKER = "search_worker"

# =============================================================================
# Serializer Types
# =============================================================================

JSON_SERIALIZER = "json"

PICKLE_SERIALIZER = "pickle"

YAML_SERIALIZER = "yaml"

# =============================================================================
# Accepted Content Types
# =============================================================================

CONTENT_JSON = "application/json"

CONTENT_PICKLE = "application/x-python-serialize"

# =============================================================================
# Task Metadata Keys
# =============================================================================

TASK_ID = "task_id"

TASK_NAME = "task_name"

QUEUE_NAME = "queue"

WORKER_NAME = "worker"

RETRY_COUNT = "retry_count"

START_TIME = "start_time"

END_TIME = "end_time"

DURATION = "duration"