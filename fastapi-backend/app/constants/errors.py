"""
Application error code constants.

This module defines standardized error codes used throughout the
Team Productivity Platform.

These codes are intended for:
- API responses
- Exception handlers
- Logging
- Frontend error handling
- Testing

Human-readable messages belong in app.constants.messages.
"""

from __future__ import annotations

# =============================================================================
# General Errors
# =============================================================================

UNKNOWN_ERROR = "UNKNOWN_ERROR"

INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"

SERVICE_UNAVAILABLE = "SERVICE_UNAVAILABLE"

NOT_IMPLEMENTED = "NOT_IMPLEMENTED"

CONFIGURATION_ERROR = "CONFIGURATION_ERROR"

DEPENDENCY_ERROR = "DEPENDENCY_ERROR"

# =============================================================================
# Validation Errors
# =============================================================================

VALIDATION_ERROR = "VALIDATION_ERROR"

INVALID_INPUT = "INVALID_INPUT"

INVALID_REQUEST = "INVALID_REQUEST"

INVALID_PARAMETER = "INVALID_PARAMETER"

INVALID_QUERY = "INVALID_QUERY"

MISSING_REQUIRED_FIELD = "MISSING_REQUIRED_FIELD"

INVALID_JSON = "INVALID_JSON"

# =============================================================================
# Authentication Errors
# =============================================================================

INVALID_CREDENTIALS = "INVALID_CREDENTIALS"

INVALID_TOKEN = "INVALID_TOKEN"

TOKEN_EXPIRED = "TOKEN_EXPIRED"

TOKEN_REVOKED = "TOKEN_REVOKED"

TOKEN_TYPE_INVALID = "TOKEN_TYPE_INVALID"

UNAUTHORIZED = "UNAUTHORIZED"

EMAIL_NOT_VERIFIED = "EMAIL_NOT_VERIFIED"

ACCOUNT_LOCKED = "ACCOUNT_LOCKED"

ACCOUNT_DISABLED = "ACCOUNT_DISABLED"

PASSWORD_INCORRECT = "PASSWORD_INCORRECT"

SESSION_EXPIRED = "SESSION_EXPIRED"

SESSION_NOT_FOUND = "SESSION_NOT_FOUND"

# =============================================================================
# Authorization Errors
# =============================================================================

FORBIDDEN = "FORBIDDEN"

INSUFFICIENT_PERMISSIONS = "INSUFFICIENT_PERMISSIONS"

ROLE_NOT_ALLOWED = "ROLE_NOT_ALLOWED"

ACCESS_DENIED = "ACCESS_DENIED"

# =============================================================================
# User Errors
# =============================================================================

USER_NOT_FOUND = "USER_NOT_FOUND"

USER_ALREADY_EXISTS = "USER_ALREADY_EXISTS"

EMAIL_ALREADY_EXISTS = "EMAIL_ALREADY_EXISTS"

USERNAME_ALREADY_EXISTS = "USERNAME_ALREADY_EXISTS"

INVALID_USER = "INVALID_USER"

USER_INACTIVE = "USER_INACTIVE"

# =============================================================================
# Password Errors
# =============================================================================

PASSWORD_TOO_WEAK = "PASSWORD_TOO_WEAK"

PASSWORD_MISMATCH = "PASSWORD_MISMATCH"

PASSWORD_REUSE = "PASSWORD_REUSE"

PASSWORD_RESET_EXPIRED = "PASSWORD_RESET_EXPIRED"

PASSWORD_RESET_INVALID = "PASSWORD_RESET_INVALID"

# =============================================================================
# Email Errors
# =============================================================================

EMAIL_SEND_FAILED = "EMAIL_SEND_FAILED"

EMAIL_VERIFICATION_EXPIRED = "EMAIL_VERIFICATION_EXPIRED"

EMAIL_VERIFICATION_INVALID = "EMAIL_VERIFICATION_INVALID"

INVALID_EMAIL = "INVALID_EMAIL"

EMAIL_ALREADY_VERIFIED = "EMAIL_ALREADY_VERIFIED"

# =============================================================================
# Note Errors
# =============================================================================

NOTE_NOT_FOUND = "NOTE_NOT_FOUND"

NOTE_ALREADY_ARCHIVED = "NOTE_ALREADY_ARCHIVED"

NOTE_ALREADY_RESTORED = "NOTE_ALREADY_RESTORED"

NOTE_CONVERSION_FAILED = "NOTE_CONVERSION_FAILED"

# =============================================================================
# File Upload Errors
# =============================================================================

FILE_NOT_FOUND = "FILE_NOT_FOUND"

FILE_TOO_LARGE = "FILE_TOO_LARGE"

INVALID_FILE_TYPE = "INVALID_FILE_TYPE"

FILE_UPLOAD_FAILED = "FILE_UPLOAD_FAILED"

FILE_DELETE_FAILED = "FILE_DELETE_FAILED"

FILE_PROCESSING_FAILED = "FILE_PROCESSING_FAILED"

# =============================================================================
# Open Library Errors
# =============================================================================

BOOK_NOT_FOUND = "BOOK_NOT_FOUND"

BOOK_SEARCH_FAILED = "BOOK_SEARCH_FAILED"

OPEN_LIBRARY_UNAVAILABLE = "OPEN_LIBRARY_UNAVAILABLE"

EXTERNAL_API_ERROR = "EXTERNAL_API_ERROR"

# =============================================================================
# Database Errors
# =============================================================================

DATABASE_ERROR = "DATABASE_ERROR"

DATABASE_CONNECTION_ERROR = "DATABASE_CONNECTION_ERROR"

DATABASE_TIMEOUT = "DATABASE_TIMEOUT"

DATABASE_CONSTRAINT_ERROR = "DATABASE_CONSTRAINT_ERROR"

RECORD_NOT_FOUND = "RECORD_NOT_FOUND"

DUPLICATE_RECORD = "DUPLICATE_RECORD"

TRANSACTION_FAILED = "TRANSACTION_FAILED"

# =============================================================================
# Cache Errors
# =============================================================================

CACHE_ERROR = "CACHE_ERROR"

CACHE_MISS = "CACHE_MISS"

CACHE_CONNECTION_ERROR = "CACHE_CONNECTION_ERROR"

# =============================================================================
# Redis Errors
# =============================================================================

REDIS_ERROR = "REDIS_ERROR"

REDIS_CONNECTION_ERROR = "REDIS_CONNECTION_ERROR"

REDIS_TIMEOUT = "REDIS_TIMEOUT"

# =============================================================================
# Celery Errors
# =============================================================================

TASK_FAILED = "TASK_FAILED"

TASK_TIMEOUT = "TASK_TIMEOUT"

QUEUE_UNAVAILABLE = "QUEUE_UNAVAILABLE"

# =============================================================================
# Search Errors
# =============================================================================

SEARCH_FAILED = "SEARCH_FAILED"

INVALID_SEARCH_QUERY = "INVALID_SEARCH_QUERY"

SEARCH_INDEX_ERROR = "SEARCH_INDEX_ERROR"

# =============================================================================
# Pagination Errors
# =============================================================================

INVALID_PAGE = "INVALID_PAGE"

INVALID_PAGE_SIZE = "INVALID_PAGE_SIZE"

PAGE_OUT_OF_RANGE = "PAGE_OUT_OF_RANGE"

# =============================================================================
# Rate Limiting Errors
# =============================================================================

RATE_LIMIT_EXCEEDED = "RATE_LIMIT_EXCEEDED"

TOO_MANY_REQUESTS = "TOO_MANY_REQUESTS"

# =============================================================================
# HTTP Errors
# =============================================================================

BAD_REQUEST = "BAD_REQUEST"

NOT_FOUND = "NOT_FOUND"

METHOD_NOT_ALLOWED = "METHOD_NOT_ALLOWED"

CONFLICT = "CONFLICT"

UNSUPPORTED_MEDIA_TYPE = "UNSUPPORTED_MEDIA_TYPE"

REQUEST_TIMEOUT = "REQUEST_TIMEOUT"

# =============================================================================
# Storage Errors
# =============================================================================

STORAGE_ERROR = "STORAGE_ERROR"

MINIO_ERROR = "MINIO_ERROR"

S3_ERROR = "S3_ERROR"

UPLOAD_DIRECTORY_NOT_FOUND = "UPLOAD_DIRECTORY_NOT_FOUND"

# =============================================================================
# Feature Flags
# =============================================================================

FEATURE_DISABLED = "FEATURE_DISABLED"

# =============================================================================
# Logging Errors
# =============================================================================

LOGGING_ERROR = "LOGGING_ERROR"

# =============================================================================
# Miscellaneous
# =============================================================================

OPERATION_FAILED = "OPERATION_FAILED"

RESOURCE_NOT_FOUND = "RESOURCE_NOT_FOUND"

RESOURCE_ALREADY_EXISTS = "RESOURCE_ALREADY_EXISTS"

INVALID_STATE = "INVALID_STATE"

TIMEOUT = "TIMEOUT"

UNKNOWN_EXCEPTION = "UNKNOWN_EXCEPTION"