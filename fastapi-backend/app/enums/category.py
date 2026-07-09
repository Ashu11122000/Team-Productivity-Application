"""
Category-related enumerations.

These enums define the business rules for categories used throughout
the Team Productivity Platform.

Shared across:

- SQLAlchemy Models
- Pydantic Schemas
- Repository Layer
- Service Layer
- Search Module
- Analytics
- API Routers
"""

from enum import StrEnum


class CategoryType(StrEnum):
    """
    Functional purpose of a category.
    """

    PERSONAL = "personal"
    WORK = "work"
    STUDY = "study"
    PROJECT = "project"
    TEAM = "team"
    KNOWLEDGE = "knowledge"
    BOOK = "book"
    OTHER = "other"


class CategoryScope(StrEnum):
    """
    Visibility scope of a category.
    """

    USER = "user"
    WORKSPACE = "workspace"
    TEAM = "team"
    GLOBAL = "global"
    SYSTEM = "system"


class CategoryStatus(StrEnum):
    """
    Lifecycle status of a category.
    """

    ACTIVE = "active"
    ARCHIVED = "archived"
    DELETED = "deleted"


class CategoryVisibility(StrEnum):
    """
    Visibility level of a category.
    """

    PRIVATE = "private"
    SHARED = "shared"
    PUBLIC = "public"


class CategoryColor(StrEnum):
    """
    Default UI color identifiers.

    These are semantic color names instead of CSS values,
    allowing the frontend to map them to themes.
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


class CategorySortField(StrEnum):
    """
    Supported category sorting fields.
    """

    NAME = "name"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    DISPLAY_ORDER = "display_order"


class CategorySortOrder(StrEnum):
    """
    Sorting direction.
    """

    ASC = "asc"
    DESC = "desc"