"""
Attachment-related enumerations.

These enums define the supported attachment metadata used across the
Team Productivity Platform.

They are shared by:

- SQLAlchemy Models
- Pydantic Schemas
- Storage Service
- Upload APIs
- MinIO / AWS S3 Integrations
- Background Tasks
- Notification & Activity Logging
"""

from enum import StrEnum


class AttachmentType(StrEnum):
    """High-level attachment type."""

    IMAGE = "image"
    VIDEO = "video"
    AUDIO = "audio"
    DOCUMENT = "document"
    PDF = "pdf"
    SPREADSHEET = "spreadsheet"
    PRESENTATION = "presentation"
    ARCHIVE = "archive"
    TEXT = "text"
    CODE = "code"
    FONT = "font"
    OTHER = "other"


class AttachmentStatus(StrEnum):
    """Attachment lifecycle status."""

    PENDING = "pending"
    UPLOADING = "uploading"
    PROCESSING = "processing"
    AVAILABLE = "available"
    FAILED = "failed"
    DELETED = "deleted"


class AttachmentVisibility(StrEnum):
    """Attachment visibility."""

    PRIVATE = "private"
    TEAM = "team"
    WORKSPACE = "workspace"
    PUBLIC = "public"


class AttachmentOwnerType(StrEnum):
    """Entity that owns an attachment."""

    USER = "user"
    NOTE = "note"
    COMMENT = "comment"
    TASK = "task"
    PROJECT = "project"
    TEAM = "team"
    WORKSPACE = "workspace"
    BOOK = "book"


class AttachmentStorageProvider(StrEnum):
    """Physical storage backend."""

    LOCAL = "local"
    MINIO = "minio"
    S3 = "s3"


class AttachmentScanStatus(StrEnum):
    """Malware/security scan status."""

    PENDING = "pending"
    CLEAN = "clean"
    INFECTED = "infected"
    FAILED = "failed"
    SKIPPED = "skipped"