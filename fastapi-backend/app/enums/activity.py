"""
Activity and audit-related enumerations.

These enums are shared across:

- Activity Log models
- Audit services
- Background tasks
- Analytics
- Notification events
- API responses

They provide a centralized source of truth for activity
classification and eliminate magic strings throughout the codebase.
"""

from enum import StrEnum


class ActivityAction(StrEnum):
    """Actions performed within the system."""

    CREATE = "create"
    READ = "read"
    UPDATE = "update"
    DELETE = "delete"
    RESTORE = "restore"
    ARCHIVE = "archive"

    LOGIN = "login"
    LOGOUT = "logout"
    REGISTER = "register"
    VERIFY_EMAIL = "verify_email"
    RESET_PASSWORD = "reset_password"
    CHANGE_PASSWORD = "change_password"
    REFRESH_TOKEN = "refresh_token"

    UPLOAD = "upload"
    DOWNLOAD = "download"
    EXPORT = "export"
    IMPORT = "import"

    SHARE = "share"
    ASSIGN = "assign"
    UNASSIGN = "unassign"

    CREATE_COMMENT = "create_comment"
    UPDATE_COMMENT = "update_comment"
    DELETE_COMMENT = "delete_comment"

    CREATE_NOTE = "create_note"
    UPDATE_NOTE = "update_note"
    DELETE_NOTE = "delete_note"
    ARCHIVE_NOTE = "archive_note"

    CREATE_TASK = "create_task"
    UPDATE_TASK = "update_task"
    DELETE_TASK = "delete_task"
    COMPLETE_TASK = "complete_task"

    CREATE_PROJECT = "create_project"
    UPDATE_PROJECT = "update_project"
    DELETE_PROJECT = "delete_project"

    CREATE_TEAM = "create_team"
    UPDATE_TEAM = "update_team"
    DELETE_TEAM = "delete_team"

    INVITE_MEMBER = "invite_member"
    REMOVE_MEMBER = "remove_member"

    SEARCH = "search"

    UNKNOWN = "unknown"


class ActivityEntity(StrEnum):
    """Entity affected by an activity."""

    USER = "user"
    ROLE = "role"
    PERMISSION = "permission"

    NOTE = "note"
    CATEGORY = "category"
    TAG = "tag"
    BOOK = "book"

    TASK = "task"
    PROJECT = "project"

    WORKSPACE = "workspace"
    TEAM = "team"

    COMMENT = "comment"
    ATTACHMENT = "attachment"

    NOTIFICATION = "notification"

    SESSION = "session"

    FILE = "file"

    SYSTEM = "system"

    UNKNOWN = "unknown"


class ActivitySeverity(StrEnum):
    """Severity level of an activity."""

    INFO = "info"
    SUCCESS = "success"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


class ActivityStatus(StrEnum):
    """Execution status of an activity."""

    SUCCESS = "success"
    FAILED = "failed"
    PARTIAL = "partial"
    PENDING = "pending"