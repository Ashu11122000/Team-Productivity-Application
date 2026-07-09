"""
Common enumerations shared across the Team Productivity Platform.

This module contains generic enums that are reused throughout
multiple domains to eliminate duplicated values and magic strings.

Used by:

- SQLAlchemy Models
- Pydantic Schemas
- Repository Layer
- Service Layer
- Search
- API Routers
- Background Tasks
- Analytics
- Notifications
"""

from enum import StrEnum


class Status(StrEnum):
    """Generic lifecycle status."""

    ACTIVE = "active"
    INACTIVE = "inactive"
    PENDING = "pending"
    ARCHIVED = "archived"
    DELETED = "deleted"


class Visibility(StrEnum):
    """Generic resource visibility."""

    PRIVATE = "private"
    TEAM = "team"
    WORKSPACE = "workspace"
    PUBLIC = "public"


class SortOrder(StrEnum):
    """Sorting direction."""

    ASC = "asc"
    DESC = "desc"


class SortDirection(StrEnum):
    """Alternative naming for sorting direction."""

    ASCENDING = "ascending"
    DESCENDING = "descending"


class Priority(StrEnum):
    """Generic priority levels."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class YesNo(StrEnum):
    """Boolean-like values for serialization."""

    YES = "yes"
    NO = "no"


class EnabledDisabled(StrEnum):
    """Enable/disable state."""

    ENABLED = "enabled"
    DISABLED = "disabled"


class ActiveInactive(StrEnum):
    """Active/inactive state."""

    ACTIVE = "active"
    INACTIVE = "inactive"


class Environment(StrEnum):
    """Application runtime environment."""

    DEVELOPMENT = "development"
    TESTING = "testing"
    STAGING = "staging"
    PRODUCTION = "production"


class Theme(StrEnum):
    """UI theme."""

    SYSTEM = "system"
    LIGHT = "light"
    DARK = "dark"


class Language(StrEnum):
    """Supported application languages."""

    ENGLISH = "en"
    HINDI = "hi"


class TimeFormat(StrEnum):
    """Preferred time display format."""

    HOUR_12 = "12h"
    HOUR_24 = "24h"


class DateFormat(StrEnum):
    """Preferred date display format."""

    YYYY_MM_DD = "yyyy-mm-dd"
    DD_MM_YYYY = "dd-mm-yyyy"
    MM_DD_YYYY = "mm-dd-yyyy"


class Currency(StrEnum):
    """Supported default currencies."""

    INR = "INR"
    USD = "USD"
    EUR = "EUR"


class EntityType(StrEnum):
    """Common entity types used across the platform."""

    USER = "user"
    NOTE = "note"
    TASK = "task"
    CATEGORY = "category"
    TAG = "tag"
    BOOK = "book"
    COMMENT = "comment"
    ATTACHMENT = "attachment"
    NOTIFICATION = "notification"
    PROJECT = "project"
    TEAM = "team"
    WORKSPACE = "workspace"


class OwnershipType(StrEnum):
    """Generic ownership scope."""

    USER = "user"
    TEAM = "team"
    WORKSPACE = "workspace"
    SYSTEM = "system"


class ExportFormat(StrEnum):
    """Supported export formats."""

    CSV = "csv"
    JSON = "json"
    PDF = "pdf"
    XLSX = "xlsx"


class ImportFormat(StrEnum):
    """Supported import formats."""

    CSV = "csv"
    JSON = "json"
    XLSX = "xlsx"