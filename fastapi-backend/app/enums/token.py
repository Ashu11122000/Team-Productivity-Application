"""
JWT token-related enumerations.

These enums define the business rules for authentication tokens
throughout the Team Productivity Platform.

Shared across:

- Security Utilities
- Authentication Service
- JWT Dependencies
- SQLAlchemy Models
- Pydantic Schemas
- User Sessions
- API Routers
- NestJS JWT Validation
"""

from enum import StrEnum


class TokenType(StrEnum):
    """
    Supported JWT token types.
    """

    ACCESS = "access"
    REFRESH = "refresh"
    EMAIL_VERIFICATION = "email_verification"
    PASSWORD_RESET = "password_reset"
    API_KEY = "api_key"


class TokenStatus(StrEnum):
    """
    Token lifecycle status.
    """

    ACTIVE = "active"
    EXPIRED = "expired"
    REVOKED = "revoked"
    INVALID = "invalid"
    BLACKLISTED = "blacklisted"


class TokenSubject(StrEnum):
    """
    JWT subject type.
    """

    USER = "user"
    SERVICE = "service"
    SYSTEM = "system"


class TokenAudience(StrEnum):
    """
    Intended audience of a token.
    """

    WEB = "web"
    MOBILE = "mobile"
    API = "api"
    INTERNAL = "internal"
    ALL = "all"


class TokenIssuer(StrEnum):
    """
    Logical JWT issuer.

    The actual issuer string should be configured through
    app.core.config.settings.JWT_ISSUER.
    """

    FASTAPI = "fastapi"
    AUTH_SERVICE = "auth_service"


class TokenAlgorithm(StrEnum):
    """
    Supported JWT signing algorithms.

    The active algorithm should always come from
    app.core.config.settings.JWT_ALGORITHM.
    """

    HS256 = "HS256"
    HS384 = "HS384"
    HS512 = "HS512"


class TokenTransport(StrEnum):
    """
    Token transport mechanism.
    """

    BEARER = "Bearer"
    COOKIE = "Cookie"
    HEADER = "Header"


class SessionType(StrEnum):
    """
    User session type.
    """

    WEB = "web"
    MOBILE = "mobile"
    API = "api"


class SessionStatus(StrEnum):
    """
    User session status.
    """

    ACTIVE = "active"
    EXPIRED = "expired"
    REVOKED = "revoked"
    LOGGED_OUT = "logged_out"


class RefreshTokenRotation(StrEnum):
    """
    Refresh token rotation strategy.
    """

    DISABLED = "disabled"
    OPTIONAL = "optional"
    REQUIRED = "required"