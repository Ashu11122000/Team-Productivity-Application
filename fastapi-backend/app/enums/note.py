"""
Email-related enumerations.

These enums provide a centralized source of truth for email workflows
throughout the Team Productivity Platform.

Shared across:

- Email Service
- SMTP Integration
- Celery Tasks
- Notification Service
- Authentication Service
- User Service
- Activity Logging
- API Routers
"""

from enum import StrEnum


class EmailProvider(StrEnum):
    """Supported email providers."""

    SMTP = "smtp"
    SENDGRID = "sendgrid"
    AWS_SES = "aws_ses"
    MAILGUN = "mailgun"
    RESEND = "resend"


class EmailTemplate(StrEnum):
    """Supported email templates."""

    WELCOME = "welcome"
    EMAIL_VERIFICATION = "email_verification"
    PASSWORD_RESET = "password_reset"
    PASSWORD_CHANGED = "password_changed"
    LOGIN_ALERT = "login_alert"

    ACCOUNT_ACTIVATED = "account_activated"
    ACCOUNT_DEACTIVATED = "account_deactivated"

    TEAM_INVITATION = "team_invitation"
    WORKSPACE_INVITATION = "workspace_invitation"
    PROJECT_INVITATION = "project_invitation"

    COMMENT_NOTIFICATION = "comment_notification"
    TASK_ASSIGNED = "task_assigned"
    TASK_REMINDER = "task_reminder"
    DEADLINE_REMINDER = "deadline_reminder"

    GENERAL_NOTIFICATION = "general_notification"


class EmailStatus(StrEnum):
    """Email delivery status."""

    QUEUED = "queued"
    PROCESSING = "processing"
    SENT = "sent"
    DELIVERED = "delivered"
    OPENED = "opened"
    CLICKED = "clicked"
    BOUNCED = "bounced"
    FAILED = "failed"
    CANCELLED = "cancelled"


class EmailPriority(StrEnum):
    """Email sending priority."""

    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"


class EmailRecipientType(StrEnum):
    """Recipient category."""

    TO = "to"
    CC = "cc"
    BCC = "bcc"


class EmailContentType(StrEnum):
    """Supported email content formats."""

    HTML = "html"
    TEXT = "text"
    MULTIPART = "multipart"


class EmailVerificationStatus(StrEnum):
    """Email verification state."""

    PENDING = "pending"
    VERIFIED = "verified"
    EXPIRED = "expired"
    FAILED = "failed"


class EmailQueue(StrEnum):
    """Logical email queues for asynchronous processing."""

    DEFAULT = "default"
    AUTH = "auth"
    NOTIFICATIONS = "notifications"
    INVITATIONS = "invitations"
    REMINDERS = "reminders"
    SYSTEM = "system"