"""
Application message constants.

This module centralizes all human-readable messages used throughout
the Team Productivity Platform.

Machine-readable error codes belong in app.constants.errors.
"""

from __future__ import annotations

# =============================================================================
# General Messages
# =============================================================================

SUCCESS = "Operation completed successfully."

FAILED = "Operation failed."

CREATED = "Resource created successfully."

UPDATED = "Resource updated successfully."

DELETED = "Resource deleted successfully."

ARCHIVED = "Resource archived successfully."

RESTORED = "Resource restored successfully."

NOT_FOUND = "Requested resource was not found."

NO_CONTENT = "No data available."

INVALID_REQUEST = "Invalid request."

INTERNAL_SERVER_ERROR = "An unexpected error occurred."

SERVICE_UNAVAILABLE = "Service is temporarily unavailable."

# =============================================================================
# Authentication
# =============================================================================

LOGIN_SUCCESS = "Login successful."

LOGOUT_SUCCESS = "Logout successful."

REGISTER_SUCCESS = "Registration completed successfully."

TOKEN_REFRESH_SUCCESS = "Access token refreshed successfully."

INVALID_CREDENTIALS = "Invalid email or password."

INVALID_TOKEN = "Invalid or expired token."

TOKEN_EXPIRED = "Token has expired."

UNAUTHORIZED = "Authentication required."

FORBIDDEN = "You do not have permission to perform this action."

PASSWORD_CHANGED = "Password changed successfully."

PASSWORD_RESET_EMAIL_SENT = (
    "Password reset email has been sent."
)

PASSWORD_RESET_SUCCESS = (
    "Password has been reset successfully."
)

EMAIL_VERIFICATION_SENT = (
    "Verification email has been sent."
)

EMAIL_VERIFIED = "Email verified successfully."

EMAIL_ALREADY_VERIFIED = (
    "Email has already been verified."
)

ACCOUNT_LOCKED = (
    "Your account has been temporarily locked."
)

ACCOUNT_DISABLED = (
    "Your account has been disabled."
)

SESSION_EXPIRED = (
    "Your session has expired. Please log in again."
)

# =============================================================================
# User
# =============================================================================

USER_CREATED = "User created successfully."

USER_UPDATED = "User updated successfully."

USER_DELETED = "User deleted successfully."

USER_FOUND = "User retrieved successfully."

USER_NOT_FOUND = "User not found."

PROFILE_UPDATED = "Profile updated successfully."

PREFERENCES_UPDATED = (
    "User preferences updated successfully."
)

# =============================================================================
# Notes
# =============================================================================

NOTE_CREATED = "Note created successfully."

NOTE_UPDATED = "Note updated successfully."

NOTE_DELETED = "Note deleted successfully."

NOTE_ARCHIVED = "Note archived successfully."

NOTE_RESTORED = "Note restored successfully."

NOTE_FOUND = "Note retrieved successfully."

NOTE_NOT_FOUND = "Note not found."

NOTE_CONVERTED = (
    "Note converted to task successfully."
)

# =============================================================================
# Open Library
# =============================================================================

BOOK_FOUND = "Book retrieved successfully."

BOOK_NOT_FOUND = "Book not found."

BOOK_SEARCH_COMPLETED = (
    "Book search completed successfully."
)

OPEN_LIBRARY_UNAVAILABLE = (
    "Open Library service is currently unavailable."
)

# =============================================================================
# File Upload
# =============================================================================

FILE_UPLOADED = "File uploaded successfully."

FILE_DELETED = "File deleted successfully."

FILE_RESTORED = "File restored successfully."

FILE_NOT_FOUND = "File not found."

INVALID_FILE_TYPE = (
    "Uploaded file type is not supported."
)

FILE_TOO_LARGE = (
    "Uploaded file exceeds the maximum allowed size."
)

FILE_PROCESSING_FAILED = (
    "Failed to process uploaded file."
)

# =============================================================================
# Email
# =============================================================================

EMAIL_SENT = "Email sent successfully."

EMAIL_SEND_FAILED = "Failed to send email."

WELCOME_EMAIL_SENT = (
    "Welcome email sent successfully."
)

VERIFICATION_EMAIL_SENT = (
    "Verification email sent successfully."
)

PASSWORD_RESET_EMAIL_SUCCESS = (
    "Password reset email sent successfully."
)

# =============================================================================
# Database
# =============================================================================

DATABASE_CONNECTED = (
    "Database connection established successfully."
)

DATABASE_CONNECTION_FAILED = (
    "Unable to connect to the database."
)

TRANSACTION_COMPLETED = (
    "Transaction completed successfully."
)

TRANSACTION_FAILED = (
    "Database transaction failed."
)

# =============================================================================
# Cache
# =============================================================================

CACHE_HIT = "Cache hit."

CACHE_MISS = "Cache miss."

CACHE_CLEARED = "Cache cleared successfully."

CACHE_REFRESHED = "Cache refreshed successfully."

# =============================================================================
# Redis
# =============================================================================

REDIS_CONNECTED = (
    "Redis connection established successfully."
)

REDIS_CONNECTION_FAILED = (
    "Unable to connect to Redis."
)

# =============================================================================
# Celery
# =============================================================================

TASK_QUEUED = (
    "Background task has been queued."
)

TASK_COMPLETED = (
    "Background task completed successfully."
)

TASK_FAILED = (
    "Background task failed."
)

# =============================================================================
# Search
# =============================================================================

SEARCH_COMPLETED = (
    "Search completed successfully."
)

NO_SEARCH_RESULTS = (
    "No matching results found."
)

# =============================================================================
# Validation
# =============================================================================

VALIDATION_SUCCESS = (
    "Validation completed successfully."
)

VALIDATION_FAILED = (
    "Validation failed."
)

REQUIRED_FIELD = (
    "This field is required."
)

INVALID_INPUT = (
    "Invalid input provided."
)

# =============================================================================
# Pagination
# =============================================================================

PAGE_OUT_OF_RANGE = (
    "Requested page is out of range."
)

INVALID_PAGE = (
    "Invalid page number."
)

INVALID_PAGE_SIZE = (
    "Invalid page size."
)

# =============================================================================
# Health Check
# =============================================================================

APPLICATION_HEALTHY = (
    "Application is running normally."
)

DATABASE_HEALTHY = (
    "Database is healthy."
)

REDIS_HEALTHY = (
    "Redis is healthy."
)

APPLICATION_READY = (
    "Application is ready to accept requests."
)

# =============================================================================
# Feature Flags
# =============================================================================

FEATURE_DISABLED = (
    "This feature is currently disabled."
)

# =============================================================================
# Miscellaneous
# =============================================================================

COMING_SOON = (
    "This feature will be available soon."
)

OPERATION_CANCELLED = (
    "Operation cancelled."
)

REQUEST_ACCEPTED = (
    "Request accepted successfully."
)

REQUEST_COMPLETED = (
    "Request completed successfully."
)