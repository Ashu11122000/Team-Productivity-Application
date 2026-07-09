"""
Role-Based Access Control (RBAC) constants.

This module defines all application roles, role hierarchy,
default roles, and helper collections used throughout the
Team Productivity Platform.

Role definitions belong here.

Permission definitions belong in app.constants.permissions.
"""

from __future__ import annotations

# =============================================================================
# System Roles
# =============================================================================

SUPER_ADMIN = "super_admin"

ADMIN = "admin"

MANAGER = "manager"

TEAM_LEAD = "team_lead"

EMPLOYEE = "employee"

USER = "user"

GUEST = "guest"

# =============================================================================
# Default Role
# =============================================================================

DEFAULT_ROLE = USER

# =============================================================================
# Role Hierarchy
# =============================================================================

ROLE_HIERARCHY = {
    SUPER_ADMIN: 100,
    ADMIN: 90,
    MANAGER: 70,
    TEAM_LEAD: 60,
    EMPLOYEE: 40,
    USER: 20,
    GUEST: 0,
}

# =============================================================================
# Administration Roles
# =============================================================================

ADMIN_ROLES = (
    SUPER_ADMIN,
    ADMIN,
)

# =============================================================================
# Staff Roles
# =============================================================================

STAFF_ROLES = (
    SUPER_ADMIN,
    ADMIN,
    MANAGER,
    TEAM_LEAD,
)

# =============================================================================
# Employee Roles
# =============================================================================

EMPLOYEE_ROLES = (
    TEAM_LEAD,
    EMPLOYEE,
)

# =============================================================================
# Authenticated Roles
# =============================================================================

AUTHENTICATED_ROLES = (
    SUPER_ADMIN,
    ADMIN,
    MANAGER,
    TEAM_LEAD,
    EMPLOYEE,
    USER,
)

# =============================================================================
# Public Roles
# =============================================================================

PUBLIC_ROLES = (
    GUEST,
)

# =============================================================================
# Assignable Roles
# =============================================================================

ASSIGNABLE_ROLES = (
    USER,
    EMPLOYEE,
    TEAM_LEAD,
    MANAGER,
)

# =============================================================================
# Protected Roles
# =============================================================================

PROTECTED_ROLES = (
    SUPER_ADMIN,
)

# =============================================================================
# Role Groups
# =============================================================================

ALL_ROLES = (
    SUPER_ADMIN,
    ADMIN,
    MANAGER,
    TEAM_LEAD,
    EMPLOYEE,
    USER,
    GUEST,
)

# =============================================================================
# Metadata Keys
# =============================================================================

ROLE = "role"

ROLES = "roles"

PRIMARY_ROLE = "primary_role"

ROLE_LEVEL = "role_level"

PERMISSIONS = "permissions"

# =============================================================================
# Role Actions
# =============================================================================

ASSIGN = "assign"

REMOVE = "remove"

PROMOTE = "promote"

DEMOTE = "demote"

# =============================================================================
# System Values
# =============================================================================

UNKNOWN_ROLE = "unknown"

ROLE_SEPARATOR = ","