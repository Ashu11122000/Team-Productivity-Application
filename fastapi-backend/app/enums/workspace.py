"""
Workspace-related enumerations.

These enums define the business rules for workspaces used throughout
the Team Productivity Platform.

Although workspace management is primarily handled by the NestJS backend,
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


class WorkspaceStatus(StrEnum):
    """
    Workspace lifecycle status.
    """

    ACTIVE = "active"
    ARCHIVED = "archived"
    SUSPENDED = "suspended"
    DELETED = "deleted"


class WorkspaceVisibility(StrEnum):
    """
    Workspace visibility.
    """

    PRIVATE = "private"
    ORGANIZATION = "organization"
    PUBLIC = "public"


class WorkspaceType(StrEnum):
    """
    Business classification of a workspace.
    """

    PERSONAL = "personal"
    TEAM = "team"
    ORGANIZATION = "organization"
    COMPANY = "company"
    EDUCATION = "education"
    OPEN_SOURCE = "open_source"


class WorkspaceRole(StrEnum):
    """
    Member role within a workspace.
    """

    OWNER = "owner"
    ADMIN = "admin"
    MANAGER = "manager"
    MEMBER = "member"
    GUEST = "guest"


class WorkspaceMemberStatus(StrEnum):
    """
    Workspace membership lifecycle.
    """

    INVITED = "invited"
    ACTIVE = "active"
    PENDING = "pending"
    DECLINED = "declined"
    REMOVED = "removed"
    LEFT = "left"


class WorkspaceInvitationStatus(StrEnum):
    """
    Invitation lifecycle.
    """

    PENDING = "pending"
    ACCEPTED = "accepted"
    DECLINED = "declined"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


class WorkspaceJoinPolicy(StrEnum):
    """
    Workspace joining policy.
    """

    INVITE_ONLY = "invite_only"
    REQUEST = "request"
    OPEN = "open"


class WorkspacePermissionLevel(StrEnum):
    """
    Permission level inside a workspace.
    """

    READ = "read"
    WRITE = "write"
    MANAGE = "manage"
    ADMIN = "admin"


class WorkspacePlan(StrEnum):
    """
    Workspace subscription plan.

    This represents the logical plan only.
    Billing configuration belongs in the billing module.
    """

    FREE = "free"
    STARTER = "starter"
    PROFESSIONAL = "professional"
    ENTERPRISE = "enterprise"


class WorkspaceSortField(StrEnum):
    """
    Supported workspace sorting fields.
    """

    NAME = "name"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    MEMBER_COUNT = "member_count"


class WorkspaceSortOrder(StrEnum):
    """
    Sorting direction.
    """

    ASC = "asc"
    DESC = "desc"