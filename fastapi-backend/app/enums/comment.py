"""
Comment-related enumerations.

These enums define the business states and classifications for comments
throughout the Team Productivity Platform.

Shared across:

- SQLAlchemy Models
- Pydantic Schemas
- Repository Layer
- Service Layer
- Notification Service
- Activity Logging
- Search
- API Routers
"""

from enum import StrEnum


class CommentStatus(StrEnum):
    """Lifecycle status of a comment."""

    ACTIVE = "active"
    EDITED = "edited"
    RESOLVED = "resolved"
    ARCHIVED = "archived"
    DELETED = "deleted"


class CommentType(StrEnum):
    """Business type of a comment."""

    GENERAL = "general"
    REPLY = "reply"
    SYSTEM = "system"
    REVIEW = "review"
    FEEDBACK = "feedback"


class CommentVisibility(StrEnum):
    """Visibility scope of a comment."""

    PRIVATE = "private"
    TEAM = "team"
    WORKSPACE = "workspace"
    PUBLIC = "public"


class CommentOwnerType(StrEnum):
    """Entity that owns a comment."""

    NOTE = "note"
    TASK = "task"
    PROJECT = "project"
    TEAM = "team"
    WORKSPACE = "workspace"
    ATTACHMENT = "attachment"


class CommentMentionType(StrEnum):
    """Supported mention types."""

    USER = "user"
    TEAM = "team"
    ROLE = "role"


class CommentSortField(StrEnum):
    """Supported sorting fields."""

    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"


class CommentSortOrder(StrEnum):
    """Sorting direction."""

    ASC = "asc"
    DESC = "desc"