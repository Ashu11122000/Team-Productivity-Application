"""
Logging-related constants.

This module centralizes reusable logging constants used throughout
the Team Productivity Platform.

Logger configuration, handlers, formatters, and logging setup
belong in app.core.logging.
"""

from __future__ import annotations

# =============================================================================
# Logger Names
# =============================================================================

ROOT_LOGGER = "root"

APP_LOGGER = "app"

API_LOGGER = "api"

AUTH_LOGGER = "auth"

DATABASE_LOGGER = "database"

SECURITY_LOGGER = "security"

EMAIL_LOGGER = "email"

CACHE_LOGGER = "cache"

REDIS_LOGGER = "redis"

CELERY_LOGGER = "celery"

UPLOAD_LOGGER = "upload"

SEARCH_LOGGER = "search"

OPEN_LIBRARY_LOGGER = "open_library"

MIDDLEWARE_LOGGER = "middleware"

REQUEST_LOGGER = "request"

AUDIT_LOGGER = "audit"

BACKGROUND_TASK_LOGGER = "background_task"

# =============================================================================
# Log Levels
# =============================================================================

DEBUG = "DEBUG"

INFO = "INFO"

WARNING = "WARNING"

ERROR = "ERROR"

CRITICAL = "CRITICAL"

# =============================================================================
# Log Formats
# =============================================================================

JSON = "json"

TEXT = "text"

CONSOLE = "console"

# =============================================================================
# Log Output
# =============================================================================

STDOUT = "stdout"

STDERR = "stderr"

FILE = "file"

# =============================================================================
# Log Context Keys
# =============================================================================

TIMESTAMP = "timestamp"

LEVEL = "level"

LOGGER = "logger"

MESSAGE = "message"

MODULE = "module"

FUNCTION = "function"

LINE = "line"

FILE_NAME = "file_name"

PROCESS = "process"

THREAD = "thread"

REQUEST_ID = "request_id"

CORRELATION_ID = "correlation_id"

USER_ID = "user_id"

SESSION_ID = "session_id"

TRACE_ID = "trace_id"

SPAN_ID = "span_id"

CLIENT_IP = "client_ip"

METHOD = "method"

PATH = "path"

STATUS_CODE = "status_code"

DURATION = "duration"

USER_AGENT = "user_agent"

# =============================================================================
# Event Types
# =============================================================================

APPLICATION_STARTUP = "application_startup"

APPLICATION_SHUTDOWN = "application_shutdown"

HTTP_REQUEST = "http_request"

HTTP_RESPONSE = "http_response"

DATABASE_QUERY = "database_query"

LOGIN_SUCCESS = "login_success"

LOGIN_FAILED = "login_failed"

USER_REGISTERED = "user_registered"

PASSWORD_CHANGED = "password_changed"

PASSWORD_RESET = "password_reset"

EMAIL_SENT = "email_sent"

FILE_UPLOADED = "file_uploaded"

FILE_DELETED = "file_deleted"

CACHE_HIT = "cache_hit"

CACHE_MISS = "cache_miss"

REDIS_CONNECTED = "redis_connected"

TASK_STARTED = "task_started"

TASK_COMPLETED = "task_completed"

TASK_FAILED = "task_failed"

# =============================================================================
# Exception Keys
# =============================================================================

EXCEPTION = "exception"

EXCEPTION_TYPE = "exception_type"

STACK_TRACE = "stack_trace"

ERROR_CODE = "error_code"

# =============================================================================
# Performance Metrics
# =============================================================================

DATABASE_TIME = "database_time"

REQUEST_TIME = "request_time"

CACHE_TIME = "cache_time"

UPLOAD_TIME = "upload_time"

PROCESSING_TIME = "processing_time"

# =============================================================================
# Audit Events
# =============================================================================

CREATE = "create"

UPDATE = "update"

DELETE = "delete"

ARCHIVE = "archive"

RESTORE = "restore"

LOGIN = "login"

LOGOUT = "logout"

EXPORT = "export"

IMPORT = "import"

DOWNLOAD = "download"

UPLOAD = "upload"

# =============================================================================
# Structured Logging Keys
# =============================================================================

EVENT = "event"

COMPONENT = "component"

SERVICE = "service"

VERSION = "version"

ENVIRONMENT = "environment"

HOST = "host"

INSTANCE = "instance"

# =============================================================================
# Default Values
# =============================================================================

DEFAULT_LOGGER = APP_LOGGER

DEFAULT_LEVEL = INFO

DEFAULT_FORMAT = JSON