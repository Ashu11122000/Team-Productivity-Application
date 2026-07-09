"""
Authentication and authorization related enumerations.

These enums provide a centralized source of truth for authentication
workflows throughout the Team Productivity Platform.

Used by:

- SQLAlchemy Models
- Pydantic Schemas
- Authentication Service
- Security Utilities
- Dependencies
- API Routers
- Background Tasks
- JWT Authentication
- Email Verification
- Password Reset
"""

from enum import StrEnum


class AuthenticationProvider(StrEnum):
    """Supported authentication providers."""

    LOCAL = "local"
    GOOGLE = "google"


class AuthenticationMethod(StrEnum):
    """Method used to authenticate a user."""

    PASSWORD = "password"
    GOOGLE_OAUTH = "google_oauth"
    ACCESS_TOKEN = "access_token"
    REFRESH_TOKEN = "refresh_token"


class AccountStatus(StrEnum):
    """Current status of a user account."""

    PENDING = "pending"
    ACTIVE = "active"
    INACTIVE = "inactive"
    LOCKED = "locked"
    SUSPENDED = "suspended"
    DISABLED = "disabled"
    DELETED = "deleted"


class EmailVerificationStatus(StrEnum):
    """Email verification state."""

    PENDING = "pending"
    VERIFIED = "verified"
    EXPIRED = "expired"


class PasswordResetStatus(StrEnum):
    """Password reset request status."""

    PENDING = "pending"
    COMPLETED = "completed"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


class SessionStatus(StrEnum):
    """User session lifecycle."""

    ACTIVE = "active"
    EXPIRED = "expired"
    REVOKED = "revoked"
    LOGGED_OUT = "logged_out"


class LoginResult(StrEnum):
    """Authentication result."""

    SUCCESS = "success"
    FAILED = "failed"
    LOCKED = "locked"
    MFA_REQUIRED = "mfa_required"
    PASSWORD_EXPIRED = "password_expired"


class TwoFactorMethod(StrEnum):
    """Supported multi-factor authentication methods."""

    NONE = "none"
    TOTP = "totp"
    EMAIL = "email"
    SMS = "sms"


class DeviceType(StrEnum):
    """Client device type."""

    WEB = "web"
    MOBILE = "mobile"
    DESKTOP = "desktop"
    TABLET = "tablet"
    API = "api"
    UNKNOWN = "unknown"