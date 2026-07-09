"""
User-related enumerations.

These enums define the business rules for users, user preferences,
and user sessions throughout the Team Productivity Platform.

Shared across:

- SQLAlchemy Models
- Pydantic Schemas
- Authentication
- User Service
- Repository Layer
- Notification Service
- Analytics
- Activity Logging
- Search
- API Routers
"""

from enum import StrEnum


class UserStatus(StrEnum):
    """
    Lifecycle status of a user account.
    """

    PENDING = "pending"
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    LOCKED = "locked"
    DELETED = "deleted"


class UserPresence(StrEnum):
    """
    Real-time user presence.
    """

    ONLINE = "online"
    AWAY = "away"
    BUSY = "busy"
    OFFLINE = "offline"


class UserGender(StrEnum):
    """
    User gender.

    Values are optional and user-controlled.
    """

    MALE = "male"
    FEMALE = "female"
    NON_BINARY = "non_binary"
    PREFER_NOT_TO_SAY = "prefer_not_to_say"
    OTHER = "other"


class UserTheme(StrEnum):
    """
    UI theme preference.
    """

    SYSTEM = "system"
    LIGHT = "light"
    DARK = "dark"


class UserLanguage(StrEnum):
    """
    Preferred application language.

    Uses ISO 639-1 language codes.
    """

    ENGLISH = "en"
    HINDI = "hi"


class UserTimeFormat(StrEnum):
    """
    Preferred time display format.
    """

    HOUR_12 = "12h"
    HOUR_24 = "24h"


class UserDateFormat(StrEnum):
    """
    Preferred date display format.
    """

    YYYY_MM_DD = "yyyy-mm-dd"
    DD_MM_YYYY = "dd-mm-yyyy"
    MM_DD_YYYY = "mm-dd-yyyy"


class UserSessionType(StrEnum):
    """
    Device used for authentication.
    """

    WEB = "web"
    MOBILE = "mobile"
    DESKTOP = "desktop"
    API = "api"


class UserSessionStatus(StrEnum):
    """
    User session lifecycle.
    """

    ACTIVE = "active"
    EXPIRED = "expired"
    REVOKED = "revoked"
    LOGGED_OUT = "logged_out"


class UserNotificationPreference(StrEnum):
    """
    Notification preference.
    """

    ALL = "all"
    IMPORTANT = "important"
    MENTIONS = "mentions"
    NONE = "none"


class UserPrivacyLevel(StrEnum):
    """
    Profile visibility.
    """

    PRIVATE = "private"
    CONTACTS = "contacts"
    TEAM = "team"
    PUBLIC = "public"


class UserAccountType(StrEnum):
    """
    Classification of user accounts.
    """

    STANDARD = "standard"
    ADMINISTRATOR = "administrator"
    SERVICE = "service"
    BOT = "bot"


class UserSortField(StrEnum):
    """
    Supported sorting fields.
    """

    FIRST_NAME = "first_name"
    LAST_NAME = "last_name"
    EMAIL = "email"
    USERNAME = "username"
    CREATED_AT = "created_at"
    LAST_LOGIN_AT = "last_login_at"


class UserSortOrder(StrEnum):
    """
    Sorting direction.
    """

    ASC = "asc"
    DESC = "desc"