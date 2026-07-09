"""
Core permission utilities for the Team Productivity Platform.

This module provides the foundational classes used by the application's
Role-Based Access Control (RBAC) system.

Responsibilities
----------------
- Permission validation
- FastAPI dependency integration
- Permission checker abstraction
- Authorization helper methods

This module intentionally contains no database logic.
Permission resolution is delegated to user_permissions.py.
"""

from __future__ import annotations

from collections.abc import Iterable

from fastapi import HTTPException, status

from app.core.logging import get_logger
from app.enums.permission import PermissionType

logger = get_logger(__name__)


class PermissionChecker:
    """
    FastAPI dependency used to enforce one or more permissions.

    Example
    -------
    @router.post(
        "/notes",
        dependencies=[Depends(PermissionChecker(PermissionType.NOTES_CREATE))]
    )

    Multiple permissions:

    Depends(
        PermissionChecker(
            PermissionType.NOTES_CREATE,
            PermissionType.NOTES_UPDATE,
        )
    )

    The dependency expects the authenticated user object to expose a
    ``permissions`` attribute containing an iterable of PermissionType values
    or their string representations.
    """

    def __init__(self, *required_permissions: PermissionType) -> None:
        if not required_permissions:
            raise ValueError(
                "PermissionChecker requires at least one permission."
            )

        self._required_permissions: tuple[PermissionType, ...] = (
            required_permissions
        )

    @property
    def required_permissions(self) -> tuple[PermissionType, ...]:
        """Return the permissions required by this checker."""
        return self._required_permissions

    async def __call__(self, current_user: object) -> object:
        """
        Validate that the current user possesses all required permissions.

        Parameters
        ----------
        current_user:
            Authenticated user object.

        Returns
        -------
        object
            The authenticated user.

        Raises
        ------
        HTTPException
            If the user lacks one or more required permissions.
        """
        permissions = getattr(current_user, "permissions", None)

        if permissions is None:
            logger.warning(
                "Authenticated user has no permissions attribute."
            )
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied.",
            )

        if not has_permissions(
            permissions,
            self._required_permissions,
        ):
            logger.warning(
                "Permission denied for required permissions: %s",
                ", ".join(
                    permission.value
                    for permission in self._required_permissions
                ),
            )

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions.",
            )

        return current_user


def has_permission(
    user_permissions: Iterable[PermissionType | str],
    permission: PermissionType,
) -> bool:
    """
    Determine whether a permission exists.

    Parameters
    ----------
    user_permissions:
        Collection of user permissions.

    permission:
        Permission to verify.

    Returns
    -------
    bool
    """
    normalized = {
        p.value if isinstance(p, PermissionType) else str(p)
        for p in user_permissions
    }

    return permission.value in normalized


def has_permissions(
    user_permissions: Iterable[PermissionType | str],
    required_permissions: Iterable[PermissionType],
) -> bool:
    """
    Determine whether all required permissions exist.

    Parameters
    ----------
    user_permissions:
        Collection of user permissions.

    required_permissions:
        Required permissions.

    Returns
    -------
    bool
    """
    normalized = {
        p.value if isinstance(p, PermissionType) else str(p)
        for p in user_permissions
    }

    return all(
        permission.value in normalized
        for permission in required_permissions
    )