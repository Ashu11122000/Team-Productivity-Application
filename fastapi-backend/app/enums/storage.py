"""
Storage-related enumerations.

These enums define the storage domain used throughout the
Team Productivity Platform.

Shared across:

- Storage Service
- Attachment Service
- MinIO Integration
- AWS S3 Integration
- Local File Storage
- Upload APIs
- Background Tasks
- SQLAlchemy Models
- Pydantic Schemas
"""

from enum import StrEnum


class StorageProvider(StrEnum):
    """
    Physical storage backend.
    """

    LOCAL = "local"
    MINIO = "minio"
    S3 = "s3"


class StorageBucket(StrEnum):
    """
    Logical storage buckets.

    The actual bucket names should be configured in config.py/.env.
    """

    AVATARS = "avatars"
    ATTACHMENTS = "attachments"
    NOTES = "notes"
    PROJECTS = "projects"
    TEAMS = "teams"
    WORKSPACES = "workspaces"
    BOOKS = "books"
    TEMP = "temp"
    EXPORTS = "exports"
    IMPORTS = "imports"
    BACKUPS = "backups"


class StorageObjectType(StrEnum):
    """
    Business entity owning the stored object.
    """

    USER = "user"
    NOTE = "note"
    COMMENT = "comment"
    TASK = "task"
    PROJECT = "project"
    TEAM = "team"
    WORKSPACE = "workspace"
    BOOK = "book"
    ATTACHMENT = "attachment"
    SYSTEM = "system"


class StorageAccess(StrEnum):
    """
    Object access level.
    """

    PRIVATE = "private"
    TEAM = "team"
    WORKSPACE = "workspace"
    PUBLIC = "public"


class StorageStatus(StrEnum):
    """
    Storage lifecycle status.
    """

    PENDING = "pending"
    UPLOADING = "uploading"
    STORED = "stored"
    PROCESSING = "processing"
    AVAILABLE = "available"
    FAILED = "failed"
    DELETED = "deleted"


class StorageOperation(StrEnum):
    """
    Supported storage operations.
    """

    UPLOAD = "upload"
    DOWNLOAD = "download"
    COPY = "copy"
    MOVE = "move"
    DELETE = "delete"
    RESTORE = "restore"


class StorageChecksumAlgorithm(StrEnum):
    """
    Supported checksum algorithms.
    """

    MD5 = "md5"
    SHA1 = "sha1"
    SHA256 = "sha256"


class StorageCompression(StrEnum):
    """
    Compression methods.
    """

    NONE = "none"
    GZIP = "gzip"
    ZIP = "zip"


class StorageEncryption(StrEnum):
    """
    Encryption state.
    """

    NONE = "none"
    SERVER_SIDE = "server_side"
    CLIENT_SIDE = "client_side"


class StorageRetentionPolicy(StrEnum):
    """
    Object retention policy.
    """

    TEMPORARY = "temporary"
    STANDARD = "standard"
    LONG_TERM = "long_term"
    PERMANENT = "permanent"