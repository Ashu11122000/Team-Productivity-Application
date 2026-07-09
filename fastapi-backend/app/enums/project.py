"""
Project-related enumerations.

These enums define the business rules and lifecycle states for projects
throughout the Team Productivity Platform.

Although project management is primarily handled by the NestJS backend,
these enums are shared across:

- JWT Claims
- API Contracts
- SQLAlchemy Models (Future)
- Pydantic Schemas
- Analytics
- Notifications
- Activity Logging
- Search
- Next.js
- Flutter
"""

from enum import StrEnum


class ProjectStatus(StrEnum):
    """Project lifecycle status."""

    PLANNING = "planning"
    ACTIVE = "active"
    ON_HOLD = "on_hold"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    ARCHIVED = "archived"


class ProjectPriority(StrEnum):
    """Project priority."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ProjectVisibility(StrEnum):
    """Project visibility."""

    PRIVATE = "private"
    TEAM = "team"
    WORKSPACE = "workspace"
    PUBLIC = "public"


class ProjectRole(StrEnum):
    """Member role within a project."""

    OWNER = "owner"
    MANAGER = "manager"
    TEAM_LEAD = "team_lead"
    MEMBER = "member"
    VIEWER = "viewer"


class ProjectMemberStatus(StrEnum):
    """Membership status."""

    INVITED = "invited"
    ACTIVE = "active"
    DECLINED = "declined"
    REMOVED = "removed"
    LEFT = "left"


class ProjectType(StrEnum):
    """Business classification of a project."""

    PERSONAL = "personal"
    TEAM = "team"
    CLIENT = "client"
    INTERNAL = "internal"
    OPEN_SOURCE = "open_source"
    RESEARCH = "research"


class ProjectHealth(StrEnum):
    """Overall project health."""

    ON_TRACK = "on_track"
    AT_RISK = "at_risk"
    OFF_TRACK = "off_track"
    BLOCKED = "blocked"


class ProjectPhase(StrEnum):
    """Project execution phase."""

    INITIATION = "initiation"
    PLANNING = "planning"
    EXECUTION = "execution"
    MONITORING = "monitoring"
    CLOSURE = "closure"


class ProjectSortField(StrEnum):
    """Supported project sorting fields."""

    NAME = "name"
    STATUS = "status"
    PRIORITY = "priority"
    START_DATE = "start_date"
    END_DATE = "end_date"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"


class ProjectSortOrder(StrEnum):
    """Sorting direction."""

    ASC = "asc"
    DESC = "desc"