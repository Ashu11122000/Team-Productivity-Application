"""
User permission resolution utilities.

This module resolves the effective permissions granted to a user.

Responsibilities
----------------
- Resolve permissions from assigned roles
- Merge permissions from multiple roles
- Support future direct user permissions
- Provide reusable permission helper functions

This module intentionally contains no database logic.
Database-backed role resolution can replace the internal implementation
later without changing the public API.
"""

from __future__ import annotations

from collections.abc import Iterable

from app.enums.permission import PermissionType
from app.enums.role import RoleType
from app.permissions.role_permissions import ROLE_PERMISSIONS


def get_role_permissions(
    role: RoleType,
) -> frozenset[PermissionType]:
    """
    Return the permissions granted to a single role.

    Parameters
    ----------
    role:
        Application role.

    Returns
    -------
    frozenset[PermissionType]
        Immutable permission set.
    """
    return ROLE_PERMISSIONS.get(role, frozenset())


def get_user_permissions(
    roles: Iterable[RoleType],
    direct_permissions: Iterable[PermissionType] | None = None,
) -> frozenset[PermissionType]:
    """
    Resolve the effective permissions for a user.

    Permissions are calculated as the union of:

    - All permissions granted by the user's roles.
    - Any directly assigned permissions (future support).

    Parameters
    ----------
    roles:
        Roles assigned to the user.

    direct_permissions:
        Optional permissions granted directly to the user.

    Returns
    -------
    frozenset[PermissionType]
        Immutable set of effective permissions.
    """
    permissions: set[PermissionType] = set()

    for role in roles:
        permissions.update(get_role_permissions(role))

    if direct_permissions is not None:
        permissions.update(direct_permissions)

    return frozenset(permissions)


def has_permission(
    roles: Iterable[RoleType],
    permission: PermissionType,
    direct_permissions: Iterable[PermissionType] | None = None,
) -> bool:
    """
    Determine whether a user has a specific permission.

    Parameters
    ----------
    roles:
        User roles.

    permission:
        Permission to check.

    direct_permissions:
        Optional directly assigned permissions.

    Returns
    -------
    bool
    """
    return permission in get_user_permissions(
        roles=roles,
        direct_permissions=direct_permissions,
    )


def has_all_permissions(
    roles: Iterable[RoleType],
    permissions: Iterable[PermissionType],
    direct_permissions: Iterable[PermissionType] | None = None,
) -> bool:
    """
    Determine whether a user has every required permission.

    Parameters
    ----------
    roles:
        User roles.

    permissions:
        Required permissions.

    direct_permissions:
        Optional directly assigned permissions.

    Returns
    -------
    bool
    """
    granted = get_user_permissions(
        roles=roles,
        direct_permissions=direct_permissions,
    )

    return all(permission in granted for permission in permissions)


def has_any_permission(
    roles: Iterable[RoleType],
    permissions: Iterable[PermissionType],
    direct_permissions: Iterable[PermissionType] | None = None,
) -> bool:
    """
    Determine whether a user has at least one required permission.

    Parameters
    ----------
    roles:
        User roles.

    permissions:
        Permissions to evaluate.

    direct_permissions:
        Optional directly assigned permissions.

    Returns
    -------
    bool
    """
    granted = get_user_permissions(
        roles=roles,
        direct_permissions=direct_permissions,
    )

    return any(permission in granted for permission in permissions)