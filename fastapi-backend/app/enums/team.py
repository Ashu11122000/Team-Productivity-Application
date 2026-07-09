"""
Team-related enumerations.

These enums define the business rules for the Team module used
throughout the Team Productivity Platform.

Although team management is primarily handled by the NestJS backend,
these enums are shared across:

- SQLAlchemy Models (Future)
- Pydantic Schemas
- JWT Claims
- Notifications
- Activity Logging
- Analytics
- Search
- Next.js
- Flutter
"""

from enum import StrEnum


class TeamStatus(StrEnum):
    """
    Lifecycle status of a team.
    """

    ACTIVE = "active"
    ARCHIVED = "archived"
    SUSPENDED = "suspended"
    DELETED = "deleted"


class TeamVisibility(StrEnum):
    """
    Team visibility.
    """

    PRIVATE = "private"
    WORKSPACE = "workspace"
    PUBLIC = "public"


class TeamType(StrEnum):
    """
    Business classification of a team.
    """

    FUNCTIONAL = "functional"
    PROJECT = "project"
    DEPARTMENT = "department"
    CROSS_FUNCTIONAL = "cross_functional"
    SUPPORT = "support"
    CUSTOM = "custom"


class TeamRole(StrEnum):
    """
    Team member role.
    """

    OWNER = "owner"
    MANAGER = "manager"
    TEAM_LEAD = "team_lead"
    MEMBER = "member"
    GUEST = "guest"


class TeamMemberStatus(StrEnum):
    """
    Team membership lifecycle.
    """

    INVITED = "invited"
    ACTIVE = "active"
    PENDING = "pending"
    DECLINED = "declined"
    REMOVED = "removed"
    LEFT = "left"


class TeamInvitationStatus(StrEnum):
    """
    Team invitation status.
    """

    PENDING = "pending"
    ACCEPTED = "accepted"
    DECLINED = "declined"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


class TeamPermissionLevel(StrEnum):
    """
    Permission level within a team.
    """

    READ = "read"
    WRITE = "write"
    MANAGE = "manage"
    ADMIN = "admin"


class TeamJoinPolicy(StrEnum):
    """
    Team joining policy.
    """

    INVITE_ONLY = "invite_only"
    REQUEST = "request"
    OPEN = "open"


class TeamSortField(StrEnum):
    """
    Supported sorting fields.
    """

    NAME = "name"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    MEMBER_COUNT = "member_count"


class TeamSortOrder(StrEnum):
    """
    Sorting direction.
    """

    ASC = "asc"
    DESC = "desc"