"""
Permission-related enumerations.

These enums define all application permission scopes used for
Role-Based Access Control (RBAC).

Shared across:

- SQLAlchemy Models
- Pydantic Schemas
- Authorization Dependencies
- Repository Layer
- Service Layer
- FastAPI
- NestJS
- Admin Dashboard
- Activity Logging

Permission naming convention:

<resource>.<action>

Examples:

users.create
notes.read
tasks.update
projects.delete
"""

from enum import StrEnum


class Permission(StrEnum):
    """Application permission scopes."""

    # ==========================================================
    # Users
    # ==========================================================

    USERS_CREATE = "users.create"
    USERS_READ = "users.read"
    USERS_UPDATE = "users.update"
    USERS_DELETE = "users.delete"
    USERS_MANAGE = "users.manage"

    # ==========================================================
    # Roles
    # ==========================================================

    ROLES_CREATE = "roles.create"
    ROLES_READ = "roles.read"
    ROLES_UPDATE = "roles.update"
    ROLES_DELETE = "roles.delete"
    ROLES_MANAGE = "roles.manage"

    # ==========================================================
    # Permissions
    # ==========================================================

    PERMISSIONS_READ = "permissions.read"
    PERMISSIONS_MANAGE = "permissions.manage"

    # ==========================================================
    # Notes
    # ==========================================================

    NOTES_CREATE = "notes.create"
    NOTES_READ = "notes.read"
    NOTES_UPDATE = "notes.update"
    NOTES_DELETE = "notes.delete"
    NOTES_ARCHIVE = "notes.archive"
    NOTES_SHARE = "notes.share"
    NOTES_EXPORT = "notes.export"

    # ==========================================================
    # Categories
    # ==========================================================

    CATEGORIES_CREATE = "categories.create"
    CATEGORIES_READ = "categories.read"
    CATEGORIES_UPDATE = "categories.update"
    CATEGORIES_DELETE = "categories.delete"

    # ==========================================================
    # Tags
    # ==========================================================

    TAGS_CREATE = "tags.create"
    TAGS_READ = "tags.read"
    TAGS_UPDATE = "tags.update"
    TAGS_DELETE = "tags.delete"

    # ==========================================================
    # Book References
    # ==========================================================

    BOOKS_CREATE = "books.create"
    BOOKS_READ = "books.read"
    BOOKS_UPDATE = "books.update"
    BOOKS_DELETE = "books.delete"
    BOOKS_SEARCH = "books.search"

    # ==========================================================
    # Attachments
    # ==========================================================

    ATTACHMENTS_CREATE = "attachments.create"
    ATTACHMENTS_READ = "attachments.read"
    ATTACHMENTS_UPDATE = "attachments.update"
    ATTACHMENTS_DELETE = "attachments.delete"
    ATTACHMENTS_DOWNLOAD = "attachments.download"

    # ==========================================================
    # Comments
    # ==========================================================

    COMMENTS_CREATE = "comments.create"
    COMMENTS_READ = "comments.read"
    COMMENTS_UPDATE = "comments.update"
    COMMENTS_DELETE = "comments.delete"

    # ==========================================================
    # Notifications
    # ==========================================================

    NOTIFICATIONS_READ = "notifications.read"
    NOTIFICATIONS_UPDATE = "notifications.update"
    NOTIFICATIONS_DELETE = "notifications.delete"
    NOTIFICATIONS_MANAGE = "notifications.manage"

    # ==========================================================
    # Activity Logs
    # ==========================================================

    ACTIVITIES_READ = "activities.read"
    ACTIVITIES_EXPORT = "activities.export"

    # ==========================================================
    # Tasks (NestJS)
    # ==========================================================

    TASKS_CREATE = "tasks.create"
    TASKS_READ = "tasks.read"
    TASKS_UPDATE = "tasks.update"
    TASKS_DELETE = "tasks.delete"
    TASKS_ASSIGN = "tasks.assign"
    TASKS_COMPLETE = "tasks.complete"

    # ==========================================================
    # Projects
    # ==========================================================

    PROJECTS_CREATE = "projects.create"
    PROJECTS_READ = "projects.read"
    PROJECTS_UPDATE = "projects.update"
    PROJECTS_DELETE = "projects.delete"
    PROJECTS_ARCHIVE = "projects.archive"

    # ==========================================================
    # Teams
    # ==========================================================

    TEAMS_CREATE = "teams.create"
    TEAMS_READ = "teams.read"
    TEAMS_UPDATE = "teams.update"
    TEAMS_DELETE = "teams.delete"
    TEAMS_MANAGE = "teams.manage"

    # ==========================================================
    # Workspaces
    # ==========================================================

    WORKSPACES_CREATE = "workspaces.create"
    WORKSPACES_READ = "workspaces.read"
    WORKSPACES_UPDATE = "workspaces.update"
    WORKSPACES_DELETE = "workspaces.delete"
    WORKSPACES_MANAGE = "workspaces.manage"

    # ==========================================================
    # Analytics
    # ==========================================================

    ANALYTICS_READ = "analytics.read"
    ANALYTICS_EXPORT = "analytics.export"

    # ==========================================================
    # Search
    # ==========================================================

    SEARCH_USE = "search.use"

    # ==========================================================
    # File Storage
    # ==========================================================

    STORAGE_UPLOAD = "storage.upload"
    STORAGE_DOWNLOAD = "storage.download"
    STORAGE_DELETE = "storage.delete"

    # ==========================================================
    # System Administration
    # ==========================================================

    SYSTEM_SETTINGS = "system.settings"
    SYSTEM_HEALTH = "system.health"
    SYSTEM_ADMIN = "system.admin"


class PermissionGroup(StrEnum):
    """Logical grouping of permissions."""

    USERS = "users"
    ROLES = "roles"
    PERMISSIONS = "permissions"
    NOTES = "notes"
    CATEGORIES = "categories"
    TAGS = "tags"
    BOOKS = "books"
    ATTACHMENTS = "attachments"
    COMMENTS = "comments"
    NOTIFICATIONS = "notifications"
    ACTIVITIES = "activities"
    TASKS = "tasks"
    PROJECTS = "projects"
    TEAMS = "teams"
    WORKSPACES = "workspaces"
    ANALYTICS = "analytics"
    SEARCH = "search"
    STORAGE = "storage"
    SYSTEM = "system"


class PermissionAction(StrEnum):
    """Supported permission actions."""

    CREATE = "create"
    READ = "read"
    UPDATE = "update"
    DELETE = "delete"
    MANAGE = "manage"
    ARCHIVE = "archive"
    EXPORT = "export"
    IMPORT = "import"
    ASSIGN = "assign"
    COMPLETE = "complete"
    SHARE = "share"
    DOWNLOAD = "download"
    UPLOAD = "upload"
    USE = "use"