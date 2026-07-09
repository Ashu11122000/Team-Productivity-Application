"""
Central permission registry for the Team Productivity Platform.

This module provides a single source of truth for all application
permissions defined by the PermissionType enum.

Responsibilities
----------------
- Register available permissions
- Validate permission existence
- Enumerate permissions
- Provide metadata for future admin interfaces

This module intentionally contains no database logic.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from app.enums.permission import PermissionType


@dataclass(frozen=True, slots=True)
class PermissionDefinition:
    """
    Metadata describing a permission.
    """

    key: PermissionType
    name: str
    description: str


class PermissionRegistry:
    """
    Registry containing every permission supported by the application.
    """

    _permissions: dict[PermissionType, PermissionDefinition] = {
        permission: PermissionDefinition(
            key=permission,
            name=permission.name.replace("_", " ").title(),
            description=(
                f"Allows the user to perform '{permission.value}' operations."
            ),
        )
        for permission in PermissionType
    }

    @classmethod
    def exists(cls, permission: PermissionType) -> bool:
        """
        Determine whether a permission exists.
        """
        return permission in cls._permissions

    @classmethod
    def get(
        cls,
        permission: PermissionType,
    ) -> PermissionDefinition:
        """
        Retrieve a permission definition.

        Raises
        ------
        KeyError
            If the permission is not registered.
        """
        return cls._permissions[permission]

    @classmethod
    def all(
        cls,
    ) -> tuple[PermissionDefinition, ...]:
        """
        Return all registered permissions.
        """
        return tuple(cls._permissions.values())

    @classmethod
    def keys(
        cls,
    ) -> tuple[PermissionType, ...]:
        """
        Return all registered permission keys.
        """
        return tuple(cls._permissions.keys())

    @classmethod
    def values(
        cls,
    ) -> tuple[str, ...]:
        """
        Return all permission values.
        """
        return tuple(
            permission.value
            for permission in cls._permissions
        )

    @classmethod
    def count(cls) -> int:
        """
        Return the total number of registered permissions.
        """
        return len(cls._permissions)


@lru_cache(maxsize=1)
def get_permission_registry() -> PermissionRegistry:
    """
    Return the singleton permission registry.

    The registry is immutable and cached for the application's lifetime.
    """
    return PermissionRegistry()