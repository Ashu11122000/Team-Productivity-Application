"""
Role-related enumerations.

These enums define the Role-Based Access Control (RBAC) foundation
for the Team Productivity Platform.

Shared across:

- SQLAlchemy Models
- Pydantic Schemas
- Authentication Service
- Authorization Dependencies
- JWT Claims
- FastAPI
- NestJS
- Activity Logging
- Admin Dashboard
"""

from enum import StrEnum


class RoleType(StrEnum):
    """
    System-defined roles.

    These roles are seeded into the database and should remain stable.
    """

    SUPER_ADMIN = "super_admin"
    ADMIN = "admin"
    MANAGER = "manager"
    TEAM_LEAD = "team_lead"
    MEMBER = "member"
    GUEST = "guest"


class RoleScope(StrEnum):
    """
    Scope where a role is applicable.
    """

    SYSTEM = "system"
    ORGANIZATION = "organization"
    WORKSPACE = "workspace"
    TEAM = "team"
    PROJECT = "project"


class RoleStatus(StrEnum):
    """
    Lifecycle status of a role.
    """

    ACTIVE = "active"
    INACTIVE = "inactive"
    DEPRECATED = "deprecated"


class RoleCategory(StrEnum):
    """
    Classification of roles.
    """

    SYSTEM = "system"
    CUSTOM = "custom"


class RoleAssignmentStatus(StrEnum):
    """
    Status of a user's role assignment.
    """

    ACTIVE = "active"
    PENDING = "pending"
    EXPIRED = "expired"
    REVOKED = "revoked"


class RolePriority(StrEnum):
    """
    Role hierarchy priority.

    Used for conflict resolution and authorization precedence.
    """

    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"


class DefaultRole(StrEnum):
    """
    Default roles assigned automatically.

    Used during user registration and workspace/team creation.
    """

    USER = "member"
    WORKSPACE_MEMBER = "member"
    TEAM_MEMBER = "member"
    GUEST = "guest"