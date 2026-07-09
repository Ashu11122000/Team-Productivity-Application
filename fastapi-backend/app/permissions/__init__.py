"""
Permission framework for the Team Productivity Platform.

This package provides the application's Role-Based Access Control (RBAC)
implementation used across the FastAPI Identity Service.

Modules
-------
base
    Core permission checker and authorization utilities.

role_permissions
    Mapping of roles to granted permissions.

user_permissions
    Utilities for resolving a user's effective permissions.

decorators
    Decorators for protecting routes and services.

registry
    Central permission registry used throughout the application.
"""

from .base import PermissionChecker
from .decorators import require_permission
from .registry import PermissionRegistry
from .role_permissions import ROLE_PERMISSIONS
from .user_permissions import get_user_permissions

__all__ = (
    "PermissionChecker",
    "PermissionRegistry",
    "ROLE_PERMISSIONS",
    "get_user_permissions",
    "require_permission",
)