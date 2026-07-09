"""
Upload-related enumerations.

These enums define the upload workflow and business semantics used
throughout the Team Productivity Platform.

This module intentionally does NOT contain configuration values such as:

- Maximum upload size
- Upload directories
- Bucket names
- Storage endpoints
- Allowed MIME types

Those belong in:

- app.core.config
- .env

Shared across:

- Upload APIs
- Storage Service
- Attachment Service
- Background Tasks
- Image Processing
- File Processing
- SQLAlchemy Models
- Pydantic Schemas
"""

from enum import StrEnum


class UploadType(StrEnum):
    """
    Business classification of uploaded files.
    """

    AVATAR = "avatar"
    ATTACHMENT = "attachment"
    NOTE_ATTACHMENT = "note_attachment"
    COMMENT_ATTACHMENT = "comment_attachment"
    PROJECT_FILE = "project_file"
    TEAM_FILE = "team_file"
    WORKSPACE_FILE = "workspace_file"
    BOOK_COVER = "book_cover"
    EXPORT = "export"
    IMPORT = "import"
    TEMPORARY = "temporary"


class UploadStatus(StrEnum):
    """
    Upload lifecycle.
    """

    PENDING = "pending"
    UPLOADING = "uploading"
    UPLOADED = "uploaded"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
    DELETED = "deleted"


class UploadSource(StrEnum):
    """
    Origin of the upload.
    """

    WEB = "web"
    MOBILE = "mobile"
    API = "api"
    SYSTEM = "system"
    BACKGROUND_TASK = "background_task"


class UploadPurpose(StrEnum):
    """
    Business purpose of an upload.
    """

    PROFILE = "profile"
    NOTE = "note"
    COMMENT = "comment"
    PROJECT = "project"
    TEAM = "team"
    WORKSPACE = "workspace"
    BOOK = "book"
    SYSTEM = "system"


class UploadOwnership(StrEnum):
    """
    Owner of the uploaded resource.
    """

    USER = "user"
    NOTE = "note"
    COMMENT = "comment"
    TASK = "task"
    PROJECT = "project"
    TEAM = "team"
    WORKSPACE = "workspace"
    SYSTEM = "system"


class UploadProcessingStatus(StrEnum):
    """
    Background processing status.
    """

    NOT_REQUIRED = "not_required"
    QUEUED = "queued"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class UploadValidationStatus(StrEnum):
    """
    Validation status before persistence.
    """

    PENDING = "pending"
    VALID = "valid"
    INVALID = "invalid"
    REJECTED = "rejected"


class UploadConflictResolution(StrEnum):
    """
    Strategy for handling filename conflicts.
    """

    RENAME = "rename"
    REPLACE = "replace"
    SKIP = "skip"
    VERSION = "version"


class UploadVirusScanStatus(StrEnum):
    """
    Malware scan status.
    """

    NOT_SCANNED = "not_scanned"
    QUEUED = "queued"
    CLEAN = "clean"
    INFECTED = "infected"
    FAILED = "failed"