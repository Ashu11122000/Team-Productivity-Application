"""
Permission decorators and dependency factories.

This module provides convenience helpers for protecting FastAPI endpoints
using the application's Role-Based Access Control (RBAC) system.

These helpers intentionally delegate all authorization logic to
PermissionChecker, keeping this module lightweight and reusable.
"""

from __future__ import annotations

from collections.abc import Callable

from fastapi import Depends

from app.enums.permission import PermissionType
from app.permissions.base import PermissionChecker


def require_permission(
    *permissions: PermissionType,
) -> Depends:
    """
    Create a FastAPI dependency that requires one or more permissions.

    Example
    -------
    @router.post(
        "/notes",
        dependencies=[
            require_permission(PermissionType.NOTES_CREATE)
        ],
    )

    Parameters
    ----------
    *permissions:
        One or more permissions required to access the endpoint.

    Returns
    -------
    fastapi.Depends
        FastAPI dependency object.
    """
    return Depends(PermissionChecker(*permissions))


def require_any_permission(
    *permissions: PermissionType,
) -> Callable[..., object]:
    """
    Alias for future support of OR-based permission evaluation.

    Currently this behaves the same as require_permission()
    because PermissionChecker enforces all supplied permissions.

    This function is intentionally included to provide a stable API
    for future expansion without requiring changes to route definitions.

    Parameters
    ----------
    *permissions:
        Permissions required for access.

    Returns
    -------
    Callable[..., object]
        FastAPI dependency.
    """
    return Depends(PermissionChecker(*permissions))


def require_all_permissions(
    *permissions: PermissionType,
) -> Callable[..., object]:
    """
    Require all specified permissions.

    This helper mirrors the current PermissionChecker behavior and exists
    for improved readability in route declarations.

    Parameters
    ----------
    *permissions:
        Permissions that must all be granted.

    Returns
    -------
    Callable[..., object]
        FastAPI dependency.
    """
    return Depends(PermissionChecker(*permissions))