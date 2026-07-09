"""
Tag-related enumerations.

These enums define the business rules for tags used throughout the
Team Productivity Platform.

Shared across:

- SQLAlchemy Models
- Pydantic Schemas
- Repository Layer
- Service Layer
- Search
- Analytics
- Activity Logging
- API Routers
"""

from enum import StrEnum


class TagType(StrEnum):
    """
    Business classification of a tag.
    """

    GENERAL = "general"
    PERSONAL = "personal"
    WORK = "work"
    PROJECT = "project"
    TEAM = "team"
    KNOWLEDGE = "knowledge"
    BOOK = "book"
    SYSTEM = "system"


class TagScope(StrEnum):
    """
    Scope where a tag is available.
    """

    USER = "user"
    WORKSPACE = "workspace"
    TEAM = "team"
    GLOBAL = "global"
    SYSTEM = "system"


class TagStatus(StrEnum):
    """
    Lifecycle status of a tag.
    """

    ACTIVE = "active"
    ARCHIVED = "archived"
    DELETED = "deleted"


class TagVisibility(StrEnum):
    """
    Visibility level of a tag.
    """

    PRIVATE = "private"
    TEAM = "team"
    WORKSPACE = "workspace"
    PUBLIC = "public"


class TagColor(StrEnum):
    """
    Default semantic color identifiers.

    These are UI-independent names that allow the frontend
    to map colors according to the active theme.
    """

    SLATE = "slate"
    GRAY = "gray"
    RED = "red"
    ORANGE = "orange"
    AMBER = "amber"
    YELLOW = "yellow"
    LIME = "lime"
    GREEN = "green"
    EMERALD = "emerald"
    TEAL = "teal"
    CYAN = "cyan"
    SKY = "sky"
    BLUE = "blue"
    INDIGO = "indigo"
    VIOLET = "violet"
    PURPLE = "purple"
    FUCHSIA = "fuchsia"
    PINK = "pink"
    ROSE = "rose"


class TagSource(StrEnum):
    """
    Origin of a tag.
    """

    USER = "user"
    SYSTEM = "system"
    IMPORTED = "imported"
    GENERATED = "generated"


class TagSortField(StrEnum):
    """
    Supported sorting fields.
    """

    NAME = "name"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    USAGE_COUNT = "usage_count"


class TagSortOrder(StrEnum):
    """
    Sorting direction.
    """

    ASC = "asc"
    DESC = "desc"