"""
Permission constants.

This module centralizes permission identifiers used throughout the
Team Productivity Platform FastAPI backend.

These permission strings are used by:

- Authentication
- Authorization
- RBAC
- Dependencies
- Services
- API Routes

Only permissions owned by the FastAPI service belong here.

Task, Project, Workspace, Notification, Analytics, and Team
permissions belong to the NestJS backend.
"""

from __future__ import annotations

# =============================================================================
# Permission Separator
# =============================================================================

SEPARATOR = "."

WILDCARD = "*"

# =============================================================================
# Permission Actions
# =============================================================================

CREATE = "create"

READ = "read"

UPDATE = "update"

DELETE = "delete"

LIST = "list"

SEARCH = "search"

EXPORT = "export"

IMPORT = "import"

ARCHIVE = "archive"

RESTORE = "restore"

MANAGE = "manage"

# =============================================================================
# Authentication Permissions
# =============================================================================

AUTH_LOGIN = "auth.login"

AUTH_LOGOUT = "auth.logout"

AUTH_REGISTER = "auth.register"

AUTH_REFRESH_TOKEN = "auth.refresh"

AUTH_CHANGE_PASSWORD = "auth.change_password"

AUTH_RESET_PASSWORD = "auth.reset_password"

AUTH_VERIFY_EMAIL = "auth.verify_email"

# =============================================================================
# User Permissions
# =============================================================================

USER_CREATE = "users.create"

USER_READ = "users.read"

USER_UPDATE = "users.update"

USER_DELETE = "users.delete"

USER_LIST = "users.list"

USER_SEARCH = "users.search"

USER_MANAGE = "users.manage"

# =============================================================================
# Profile Permissions
# =============================================================================

PROFILE_READ = "profile.read"

PROFILE_UPDATE = "profile.update"

PROFILE_DELETE = "profile.delete"

# =============================================================================
# Notes Permissions
# =============================================================================

NOTE_CREATE = "notes.create"

NOTE_READ = "notes.read"

NOTE_UPDATE = "notes.update"

NOTE_DELETE = "notes.delete"

NOTE_LIST = "notes.list"

NOTE_SEARCH = "notes.search"

NOTE_ARCHIVE = "notes.archive"

NOTE_RESTORE = "notes.restore"

NOTE_EXPORT = "notes.export"

NOTE_IMPORT = "notes.import"

NOTE_CONVERT_TO_TASK = "notes.convert_to_task"

# =============================================================================
# Book Permissions
# =============================================================================

BOOK_SEARCH = "books.search"

BOOK_READ = "books.read"

BOOK_IMPORT = "books.import"

# =============================================================================
# File Upload Permissions
# =============================================================================

FILE_UPLOAD = "files.upload"

FILE_DOWNLOAD = "files.download"

FILE_DELETE = "files.delete"

FILE_LIST = "files.list"

# =============================================================================
# Email Permissions
# =============================================================================

EMAIL_SEND = "email.send"

EMAIL_VERIFY = "email.verify"

# =============================================================================
# Search Permissions
# =============================================================================

GLOBAL_SEARCH = "search.global"

ADVANCED_SEARCH = "search.advanced"

# =============================================================================
# Administration Permissions
# =============================================================================

SYSTEM_SETTINGS = "system.settings"

SYSTEM_HEALTH = "system.health"

SYSTEM_CACHE = "system.cache"

SYSTEM_LOGS = "system.logs"

SYSTEM_MANAGE = "system.manage"

# =============================================================================
# Permission Groups
# =============================================================================

AUTH_PERMISSIONS = (
    AUTH_LOGIN,
    AUTH_LOGOUT,
    AUTH_REGISTER,
    AUTH_REFRESH_TOKEN,
    AUTH_CHANGE_PASSWORD,
    AUTH_RESET_PASSWORD,
    AUTH_VERIFY_EMAIL,
)

USER_PERMISSIONS = (
    USER_CREATE,
    USER_READ,
    USER_UPDATE,
    USER_DELETE,
    USER_LIST,
    USER_SEARCH,
    USER_MANAGE,
)

PROFILE_PERMISSIONS = (
    PROFILE_READ,
    PROFILE_UPDATE,
    PROFILE_DELETE,
)

NOTE_PERMISSIONS = (
    NOTE_CREATE,
    NOTE_READ,
    NOTE_UPDATE,
    NOTE_DELETE,
    NOTE_LIST,
    NOTE_SEARCH,
    NOTE_ARCHIVE,
    NOTE_RESTORE,
    NOTE_EXPORT,
    NOTE_IMPORT,
    NOTE_CONVERT_TO_TASK,
)

BOOK_PERMISSIONS = (
    BOOK_SEARCH,
    BOOK_READ,
    BOOK_IMPORT,
)

FILE_PERMISSIONS = (
    FILE_UPLOAD,
    FILE_DOWNLOAD,
    FILE_DELETE,
    FILE_LIST,
)

SYSTEM_PERMISSIONS = (
    SYSTEM_SETTINGS,
    SYSTEM_HEALTH,
    SYSTEM_CACHE,
    SYSTEM_LOGS,
    SYSTEM_MANAGE,
)

ALL_PERMISSIONS = (
    AUTH_PERMISSIONS
    + USER_PERMISSIONS
    + PROFILE_PERMISSIONS
    + NOTE_PERMISSIONS
    + BOOK_PERMISSIONS
    + FILE_PERMISSIONS
    + SYSTEM_PERMISSIONS
)