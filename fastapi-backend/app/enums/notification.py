"""
Notification-related enumerations.

These enums define the business rules for the notification subsystem
used throughout the Team Productivity Platform.

Shared across:

- SQLAlchemy Models
- Pydantic Schemas
- Notification Service
- Email Service
- Background Tasks
- Activity Logging
- Analytics
- API Routers
- Flutter Push Notifications
- Next.js Notification Center
"""

from enum import StrEnum


class NotificationType(StrEnum):
    """Business category of a notification."""

    SYSTEM = "system"
    SECURITY = "security"
    AUTHENTICATION = "authentication"

    TASK = "task"
    PROJECT = "project"
    TEAM = "team"
    WORKSPACE = "workspace"

    NOTE = "note"
    COMMENT = "comment"
    ATTACHMENT = "attachment"
    BOOK_REFERENCE = "book_reference"

    ACTIVITY = "activity"
    REMINDER = "reminder"
    INVITATION = "invitation"

    EMAIL = "email"
    ANNOUNCEMENT = "announcement"


class NotificationPriority(StrEnum):
    """Notification priority."""

    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"


class NotificationStatus(StrEnum):
    """Lifecycle status of a notification."""

    PENDING = "pending"
    SENT = "sent"
    DELIVERED = "delivered"
    READ = "read"
    DISMISSED = "dismissed"
    FAILED = "failed"
    EXPIRED = "expired"


class NotificationChannel(StrEnum):
    """Delivery channel."""

    IN_APP = "in_app"
    EMAIL = "email"
    PUSH = "push"
    SMS = "sms"
    WEBHOOK = "webhook"


class NotificationAudience(StrEnum):
    """Target audience."""

    USER = "user"
    TEAM = "team"
    WORKSPACE = "workspace"
    ORGANIZATION = "organization"
    SYSTEM = "system"
    ALL = "all"


class NotificationAction(StrEnum):
    """Action associated with a notification."""

    VIEW = "view"
    OPEN = "open"
    ACCEPT = "accept"
    REJECT = "reject"
    COMPLETE = "complete"
    DISMISS = "dismiss"
    ARCHIVE = "archive"


class NotificationTrigger(StrEnum):
    """Event that generated the notification."""

    CREATED = "created"
    UPDATED = "updated"
    DELETED = "deleted"

    ASSIGNED = "assigned"
    UNASSIGNED = "unassigned"

    COMMENTED = "commented"
    MENTIONED = "mentioned"

    REMINDER = "reminder"
    DEADLINE = "deadline"

    LOGIN = "login"
    PASSWORD_CHANGED = "password_changed"
    EMAIL_VERIFIED = "email_verified"

    INVITATION_SENT = "invitation_sent"
    INVITATION_ACCEPTED = "invitation_accepted"

    SYSTEM = "system"


class NotificationFrequency(StrEnum):
    """Notification delivery preference."""

    IMMEDIATELY = "immediately"
    HOURLY = "hourly"
    DAILY = "daily"
    WEEKLY = "weekly"
    NEVER = "never"