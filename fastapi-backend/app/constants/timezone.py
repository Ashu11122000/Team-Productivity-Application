"""
Timezone and datetime-related constants.

This module centralizes reusable timezone names, datetime formats,
ISO standards, and conversion constants used throughout the
Team Productivity Platform.

Application-specific timezone configuration should be loaded
from app.core.config.settings if it becomes configurable.
"""

from __future__ import annotations

# =============================================================================
# Timezones
# =============================================================================

UTC = "UTC"

GMT = "GMT"

ASIA_KOLKATA = "Asia/Kolkata"

# =============================================================================
# ISO Standards
# =============================================================================

ISO_8601 = "ISO-8601"

RFC_3339 = "RFC-3339"

# =============================================================================
# Date Formats
# =============================================================================

DATE_FORMAT = "%Y-%m-%d"

DISPLAY_DATE_FORMAT = "%d-%m-%Y"

US_DATE_FORMAT = "%m/%d/%Y"

# =============================================================================
# Time Formats
# =============================================================================

TIME_24_HOUR = "%H:%M:%S"

TIME_12_HOUR = "%I:%M:%S %p"

# =============================================================================
# Datetime Formats
# =============================================================================

DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

DISPLAY_DATETIME_FORMAT = "%d-%m-%Y %H:%M:%S"

ISO_DATETIME_FORMAT = "%Y-%m-%dT%H:%M:%S"

ISO_DATETIME_TZ_FORMAT = "%Y-%m-%dT%H:%M:%S%z"

# =============================================================================
# Filename Timestamp Format
# =============================================================================

FILENAME_TIMESTAMP_FORMAT = "%Y%m%d_%H%M%S"

# =============================================================================
# Common Date Keys
# =============================================================================

CREATED_AT = "created_at"

UPDATED_AT = "updated_at"

DELETED_AT = "deleted_at"

ARCHIVED_AT = "archived_at"

EXPIRES_AT = "expires_at"

LAST_LOGIN = "last_login"

LAST_ACTIVITY = "last_activity"

# =============================================================================
# Time Units
# =============================================================================

SECOND = "second"

MINUTE = "minute"

HOUR = "hour"

DAY = "day"

WEEK = "week"

MONTH = "month"

YEAR = "year"

# =============================================================================
# Duration (Seconds)
# =============================================================================

SECONDS_PER_MINUTE = 60

SECONDS_PER_HOUR = 60 * SECONDS_PER_MINUTE

SECONDS_PER_DAY = 24 * SECONDS_PER_HOUR

SECONDS_PER_WEEK = 7 * SECONDS_PER_DAY

# =============================================================================
# Weekdays
# =============================================================================

MONDAY = 0

TUESDAY = 1

WEDNESDAY = 2

THURSDAY = 3

FRIDAY = 4

SATURDAY = 5

SUNDAY = 6

WEEKDAYS = (
    MONDAY,
    TUESDAY,
    WEDNESDAY,
    THURSDAY,
    FRIDAY,
    SATURDAY,
    SUNDAY,
)

# =============================================================================
# Months
# =============================================================================

JANUARY = 1

FEBRUARY = 2

MARCH = 3

APRIL = 4

MAY = 5

JUNE = 6

JULY = 7

AUGUST = 8

SEPTEMBER = 9

OCTOBER = 10

NOVEMBER = 11

DECEMBER = 12

# =============================================================================
# Relative Time
# =============================================================================

TODAY = "today"

YESTERDAY = "yesterday"

TOMORROW = "tomorrow"

THIS_WEEK = "this_week"

THIS_MONTH = "this_month"

THIS_YEAR = "this_year"