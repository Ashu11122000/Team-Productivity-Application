"""
Common validation utilities.

This module contains reusable business validation helpers that build upon
BaseValidator. These validators are shared across multiple domains such as:

- Users
- Notes
- Categories
- Tags
- Projects
- Teams
- Workspaces
- Books
- Comments

Unlike BaseValidator, these helpers understand common business concepts
such as names, titles, descriptions, colors, phone numbers, percentages,
coordinates, and enums.

All validators raise ValueError and remain framework-agnostic.
"""

from __future__ import annotations

import re
from enum import Enum
from typing import Any
from typing import Iterable
from typing import TypeVar
from uuid import UUID

from app.validators.base import BaseValidator

T = TypeVar("T")


class CommonValidator(BaseValidator):
    """
    Collection of reusable business validators.
    """

    NAME_PATTERN = r"^[A-Za-z][A-Za-z\s'.-]*$"

    HEX_COLOR_PATTERN = (
        r"^#(?:[0-9A-Fa-f]{3}|[0-9A-Fa-f]{6})$"
    )

    PHONE_PATTERN = (
        r"^\+?[1-9]\d{7,14}$"
    )

    COUNTRY_CODE_PATTERN = (
        r"^[A-Z]{2}$"
    )

    LANGUAGE_CODE_PATTERN = (
        r"^[a-z]{2}(?:-[A-Z]{2})?$"
    )

    # ---------------------------------------------------------
    # Name Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_name(
        cls,
        value: str,
        *,
        field_name: str = "Name",
        min_length: int = 2,
        max_length: int = 100,
    ) -> str:
        """
        Validate person's name.
        """

        value = cls.validate_length(
            value,
            field_name=field_name,
            min_length=min_length,
            max_length=max_length,
        )

        cls.validate_regex(
            value,
            pattern=cls.NAME_PATTERN,
            field_name=field_name,
        )

        return value

    @classmethod
    def validate_title(
        cls,
        value: str,
        *,
        field_name: str = "Title",
        min_length: int = 2,
        max_length: int = 200,
    ) -> str:
        """
        Validate title.
        """

        return cls.validate_length(
            value,
            field_name=field_name,
            min_length=min_length,
            max_length=max_length,
        )

    @classmethod
    def validate_description(
        cls,
        value: str,
        *,
        field_name: str = "Description",
        max_length: int = 5000,
    ) -> str:
        """
        Validate description.
        """

        value = cls.normalize_string(value)

        if len(value) > max_length:
            raise ValueError(
                f"{field_name} cannot exceed "
                f"{max_length} characters."
            )

        return value

    # ---------------------------------------------------------
    # Color Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_hex_color(
        cls,
        value: str,
        *,
        field_name: str = "Color",
    ) -> str:
        """
        Validate hexadecimal color.
        """

        value = value.strip()

        cls.validate_regex(
            value,
            pattern=cls.HEX_COLOR_PATTERN,
            field_name=field_name,
        )

        return value.upper()

    # ---------------------------------------------------------
    # Phone Validator
    # ---------------------------------------------------------

    @classmethod
    def validate_phone_number(
        cls,
        value: str,
        *,
        field_name: str = "Phone number",
    ) -> str:
        """
        Validate international phone number.
        """

        value = value.replace(" ", "")

        cls.validate_regex(
            value,
            pattern=cls.PHONE_PATTERN,
            field_name=field_name,
        )

        return value

    # ---------------------------------------------------------
    # UUID Collection Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_uuid_list(
        cls,
        values: Iterable[UUID | str],
        *,
        field_name: str,
        min_items: int = 1,
    ) -> list[UUID]:
        """
        Validate UUID collection.
        """

        result: list[UUID] = []

        for value in values:
            result.append(
                cls.validate_uuid(
                    value,
                    field_name=field_name,
                )
            )

        cls.validate_collection(
            result,
            field_name=field_name,
            min_items=min_items,
        )

        cls.ensure_unique(
            result,
            field_name=field_name,
        )

        return result

    # ---------------------------------------------------------
    # Enum Validator
    # ---------------------------------------------------------

    @classmethod
    def validate_enum(
        cls,
        value: Any,
        *,
        enum_class: type[Enum],
        field_name: str,
    ) -> Enum:
        """
        Validate enum value.
        """

        if isinstance(value, enum_class):
            return value

        try:
            return enum_class(value)

        except Exception as exc:
            allowed = ", ".join(
                item.value
                for item in enum_class
            )

            raise ValueError(
                f"{field_name} must be one of: "
                f"{allowed}."
            ) from exc

    # ---------------------------------------------------------
    # Positive Number Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_positive_integer(
        cls,
        value: int,
        *,
        field_name: str,
    ) -> int:
        """
        Validate positive integer.
        """

        cls.validate_integer(
            value,
            field_name=field_name,
            minimum=1,
        )

        return value

    @classmethod
    def validate_positive_float(
        cls,
        value: float,
        *,
        field_name: str,
    ) -> float:
        """
        Validate positive float.
        """

        cls.validate_float(
            value,
            field_name=field_name,
            minimum=0.0,
        )

        return value
    
        # ---------------------------------------------------------
    # Percentage Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_percentage(
        cls,
        value: float,
        *,
        field_name: str = "Percentage",
    ) -> float:
        """
        Validate percentage value.

        Valid range:
            0.0 - 100.0
        """

        return cls.validate_float(
            value,
            field_name=field_name,
            minimum=0.0,
            maximum=100.0,
        )

    # ---------------------------------------------------------
    # Geographic Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_latitude(
        cls,
        value: float,
    ) -> float:
        """
        Validate latitude.
        """

        return cls.validate_float(
            value,
            field_name="Latitude",
            minimum=-90.0,
            maximum=90.0,
        )

    @classmethod
    def validate_longitude(
        cls,
        value: float,
    ) -> float:
        """
        Validate longitude.
        """

        return cls.validate_float(
            value,
            field_name="Longitude",
            minimum=-180.0,
            maximum=180.0,
        )

    # ---------------------------------------------------------
    # Country & Language Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_country_code(
        cls,
        value: str,
    ) -> str:
        """
        Validate ISO-3166 Alpha-2 country code.
        """

        value = value.strip().upper()

        cls.validate_regex(
            value,
            pattern=cls.COUNTRY_CODE_PATTERN,
            field_name="Country code",
        )

        return value

    @classmethod
    def validate_language_code(
        cls,
        value: str,
    ) -> str:
        """
        Validate language code.

        Examples:
            en
            en-US
            fr
            hi-IN
        """

        value = value.strip()

        cls.validate_regex(
            value,
            pattern=cls.LANGUAGE_CODE_PATTERN,
            field_name="Language code",
        )

        return value

    # ---------------------------------------------------------
    # Timezone Validator
    # ---------------------------------------------------------

    @classmethod
    def validate_timezone(
        cls,
        value: str,
    ) -> str:
        """
        Validate IANA timezone.

        Example:
            Asia/Kolkata
            Europe/London
            UTC
        """

        from zoneinfo import available_timezones

        value = cls.ensure_not_blank(
            value,
            field_name="Timezone",
        )

        if value not in available_timezones():
            raise ValueError(
                "Invalid timezone."
            )

        return value

    # ---------------------------------------------------------
    # Keyword Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_keywords(
        cls,
        values: Iterable[str],
        *,
        min_items: int = 1,
        max_items: int = 25,
        max_length: int = 50,
    ) -> list[str]:
        """
        Validate keyword collection.
        """

        keywords = [
            cls.validate_length(
                cls.normalize_string(keyword),
                field_name="Keyword",
                min_length=1,
                max_length=max_length,
            )
            for keyword in values
        ]

        cls.validate_collection(
            keywords,
            field_name="Keywords",
            min_items=min_items,
            max_items=max_items,
        )

        cls.ensure_unique(
            keywords,
            field_name="Keywords",
        )

        return keywords

    # ---------------------------------------------------------
    # Duplicate Helpers
    # ---------------------------------------------------------

    @classmethod
    def ensure_no_duplicates(
        cls,
        values: Iterable[T],
        *,
        field_name: str,
    ) -> list[T]:
        """
        Ensure iterable contains unique values.
        """

        items = list(values)

        if len(items) != len(set(items)):
            raise ValueError(
                f"{field_name} contains duplicate values."
            )

        return items

    # ---------------------------------------------------------
    # Generic Collection Helpers
    # ---------------------------------------------------------

    @classmethod
    def validate_string_list(
        cls,
        values: Iterable[str],
        *,
        field_name: str,
        min_items: int = 1,
        max_items: int = 100,
        item_min_length: int = 1,
        item_max_length: int = 255,
    ) -> list[str]:
        """
        Validate list of strings.
        """

        items = [
            cls.validate_length(
                cls.normalize_string(item),
                field_name=field_name,
                min_length=item_min_length,
                max_length=item_max_length,
            )
            for item in values
        ]

        cls.validate_collection(
            items,
            field_name=field_name,
            min_items=min_items,
            max_items=max_items,
        )

        cls.ensure_unique(
            items,
            field_name=field_name,
        )

        return items

    @classmethod
    def validate_non_empty_mapping(
        cls,
        mapping: dict[Any, Any],
        *,
        field_name: str = "Mapping",
    ) -> dict[Any, Any]:
        """
        Validate dictionary is not empty.
        """

        if not mapping:
            raise ValueError(
                f"{field_name} cannot be empty."
            )

        return mapping

    @classmethod
    def validate_identifier(
        cls,
        value: str,
        *,
        field_name: str = "Identifier",
        min_length: int = 2,
        max_length: int = 100,
    ) -> str:
        """
        Validate generic identifier.

        Examples:
            project_alpha
            workspace-01
            team.backend
        """

        value = cls.validate_length(
            value,
            field_name=field_name,
            min_length=min_length,
            max_length=max_length,
        )

        pattern = r"^[A-Za-z0-9_.-]+$"

        cls.validate_regex(
            value,
            pattern=pattern,
            field_name=field_name,
        )

        return value


__all__ = [
    "CommonValidator",
]