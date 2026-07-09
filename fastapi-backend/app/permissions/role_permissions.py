"""
Default Role-Based Access Control (RBAC) permission mappings.

This module defines the default permissions granted to each application role.
It serves as the application's RBAC foundation until database-backed role
management is introduced.

Responsibilities
----------------
- Map roles to permissions
- Provide immutable permission sets
- Expose helper utilities for permission lookup

This module intentionally contains no database logic.
"""

from __future__ import annotations

from types import MappingProxyType

from app.enums.permission import PermissionType
from app.enums.role import RoleType

# ---------------------------------------------------------------------
# Common Permission Groups
# ---------------------------------------------------------------------

READ_PERMISSIONS: frozenset[PermissionType] = frozenset({
    PermissionType.NOTES_READ,
    PermissionType.BOOKS_READ,
    PermissionType.CATEGORIES_READ,
    PermissionType.TAGS_READ,
    PermissionType.NOTIFICATIONS_READ,
    PermissionType.ACTIVITIES_READ,
    PermissionType.PROJECTS_READ,
    PermissionType.TEAMS_READ,
    PermissionType.WORKSPACES_READ,
})

WRITE_PERMISSIONS: frozenset[PermissionType] = frozenset({
    PermissionType.NOTES_CREATE,
    PermissionType.NOTES_UPDATE,
    PermissionType.NOTES_DELETE,
    PermissionType.BOOKS_CREATE,
    PermissionType.BOOKS_UPDATE,
    PermissionType.BOOKS_DELETE,
    PermissionType.CATEGORIES_CREATE,
    PermissionType.CATEGORIES_UPDATE,
    PermissionType.CATEGORIES_DELETE,
    PermissionType.TAGS_CREATE,
    PermissionType.TAGS_UPDATE,
    PermissionType.TAGS_DELETE,
    PermissionType.PROJECTS_CREATE,
    PermissionType.PROJECTS_UPDATE,
    PermissionType.PROJECTS_DELETE,
    PermissionType.TEAMS_CREATE,
    PermissionType.TEAMS_UPDATE,
    PermissionType.TEAMS_DELETE,
    PermissionType.WORKSPACES_CREATE,
    PermissionType.WORKSPACES_UPDATE,
    PermissionType.WORKSPACES_DELETE,
})

TASK_PERMISSIONS: frozenset[PermissionType] = frozenset({
    PermissionType.TASKS_CREATE,
    PermissionType.TASKS_READ,
    PermissionType.TASKS_UPDATE,
    PermissionType.TASKS_DELETE,
})

COMMENT_PERMISSIONS: frozenset[PermissionType] = frozenset({
    PermissionType.COMMENTS_CREATE,
    PermissionType.COMMENTS_READ,
    PermissionType.COMMENTS_UPDATE,
    PermissionType.COMMENTS_DELETE,
})

ATTACHMENT_PERMISSIONS: frozenset[PermissionType] = frozenset({
    PermissionType.ATTACHMENTS_UPLOAD,
    PermissionType.ATTACHMENTS_READ,
    PermissionType.ATTACHMENTS_DELETE,
})

USER_PERMISSIONS: frozenset[PermissionType] = frozenset({
    PermissionType.USERS_READ,
    PermissionType.USERS_UPDATE,
})

ADMIN_PERMISSIONS: frozenset[PermissionType] = frozenset(PermissionType)

# ---------------------------------------------------------------------
# Role → Permissions Mapping
# ---------------------------------------------------------------------

ROLE_PERMISSIONS: MappingProxyType[
    RoleType,
    frozenset[PermissionType],
] = MappingProxyType(
    {
        RoleType.SUPER_ADMIN: ADMIN_PERMISSIONS,
        RoleType.ADMIN: ADMIN_PERMISSIONS,
        RoleType.MANAGER: frozenset(
            READ_PERMISSIONS
            | WRITE_PERMISSIONS
            | TASK_PERMISSIONS
            | COMMENT_PERMISSIONS
            | ATTACHMENT_PERMISSIONS
            | USER_PERMISSIONS
        ),
        RoleType.MEMBER: frozenset(
            READ_PERMISSIONS
            | TASK_PERMISSIONS
            | COMMENT_PERMISSIONS
            | ATTACHMENT_PERMISSIONS
        ),
        RoleType.GUEST: READ_PERMISSIONS,
    }
)

# ---------------------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------------------


def get_role_permissions(
    role: RoleType,
) -> frozenset[PermissionType]:
    """
    Return all permissions granted to a role.

    Parameters
    ----------
    role:
        Role whose permissions should be returned.

    Returns
    -------
    frozenset[PermissionType]
        Immutable permission set.
    """
    return ROLE_PERMISSIONS.get(role, frozenset())


def role_has_permission(
    role: RoleType,
    permission: PermissionType,
) -> bool:
    """
    Determine whether a role has a specific permission.
    """
    return permission in get_role_permissions(role)


def role_has_all_permissions(
    role: RoleType,
    permissions: set[PermissionType] | frozenset[PermissionType],
) -> bool:
    """
    Determine whether a role has all specified permissions.
    """
    granted = get_role_permissions(role)
    return permissions.issubset(granted)


def role_has_any_permission(
    role: RoleType,
    permissions: set[PermissionType] | frozenset[PermissionType],
) -> bool:
    """
    Determine whether a role has at least one specified permission.
    """
    granted = get_role_permissions(role)
    return any(permission in granted for permission in permissions)