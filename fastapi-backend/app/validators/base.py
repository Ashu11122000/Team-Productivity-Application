"""
Base validation utilities.

This module provides reusable validation helpers that can be shared across:

- Pydantic schemas
- Services
- Repositories
- API routes
- Background tasks
- Celery jobs

The validators in this module are intentionally framework-agnostic and
raise standard Python ValueError exceptions. FastAPI or Pydantic can
convert these into HTTP validation responses where appropriate.

Responsibilities
----------------
- String normalization
- Required value validation
- Length validation
- Regular expression validation
- UUID validation
- Numeric validation
- Collection validation
- Slug validation
- URL validation
- Date & datetime validation
- File validation helpers
"""

from __future__ import annotations

import re
from datetime import date, datetime
from pathlib import Path
from typing import Any
from typing import Iterable
from typing import Sequence
from typing import TypeVar
from urllib.parse import urlparse
from uuid import UUID

T = TypeVar("T")


class BaseValidator:
    """
    Collection of reusable validation helper methods.

    All methods are static because validators are stateless and reusable.
    """

    # ---------------------------------------------------------
    # String Helpers
    # ---------------------------------------------------------

    @staticmethod
    def normalize_string(value: str | None) -> str:
        """
        Normalize whitespace.

        Example:
            "   Hello    World   "
                ->
            "Hello World"
        """

        if value is None:
            return ""

        return " ".join(value.strip().split())

    @staticmethod
    def ensure_not_none(
        value: Any,
        field_name: str,
    ) -> Any:
        """
        Ensure a value is not None.
        """

        if value is None:
            raise ValueError(f"{field_name} cannot be None.")

        return value

    @staticmethod
    def ensure_not_blank(
        value: str | None,
        field_name: str,
    ) -> str:
        """
        Ensure a string is not blank.
        """

        value = BaseValidator.normalize_string(value)

        if not value:
            raise ValueError(f"{field_name} cannot be empty.")

        return value

    @staticmethod
    def validate_length(
        value: str,
        *,
        field_name: str,
        min_length: int | None = None,
        max_length: int | None = None,
    ) -> str:
        """
        Validate string length.
        """

        value = BaseValidator.ensure_not_blank(
            value=value,
            field_name=field_name,
        )

        length = len(value)

        if (
            min_length is not None
            and length < min_length
        ):
            raise ValueError(
                f"{field_name} must contain at least "
                f"{min_length} characters."
            )

        if (
            max_length is not None
            and length > max_length
        ):
            raise ValueError(
                f"{field_name} must not exceed "
                f"{max_length} characters."
            )

        return value

    @staticmethod
    def validate_regex(
        value: str,
        *,
        pattern: str,
        field_name: str,
        flags: int = 0,
    ) -> str:
        """
        Validate string against a regular expression.
        """

        value = BaseValidator.ensure_not_blank(
            value=value,
            field_name=field_name,
        )

        if re.fullmatch(pattern, value, flags) is None:
            raise ValueError(
                f"{field_name} has an invalid format."
            )

        return value

    # ---------------------------------------------------------
    # UUID Validators
    # ---------------------------------------------------------

    @staticmethod
    def validate_uuid(
        value: UUID | str,
        field_name: str,
    ) -> UUID:
        """
        Validate UUID.
        """

        if isinstance(value, UUID):
            return value

        try:
            return UUID(str(value))

        except (ValueError, TypeError) as exc:
            raise ValueError(
                f"{field_name} must be a valid UUID."
            ) from exc

    # ---------------------------------------------------------
    # Numeric Validators
    # ---------------------------------------------------------

    @staticmethod
    def validate_integer(
        value: Any,
        *,
        field_name: str,
        minimum: int | None = None,
        maximum: int | None = None,
    ) -> int:
        """
        Validate integer.
        """

        if not isinstance(value, int):
            raise ValueError(
                f"{field_name} must be an integer."
            )

        if (
            minimum is not None
            and value < minimum
        ):
            raise ValueError(
                f"{field_name} must be at least {minimum}."
            )

        if (
            maximum is not None
            and value > maximum
        ):
            raise ValueError(
                f"{field_name} must not exceed {maximum}."
            )

        return value

    @staticmethod
    def validate_float(
        value: Any,
        *,
        field_name: str,
        minimum: float | None = None,
        maximum: float | None = None,
    ) -> float:
        """
        Validate float.
        """

        if not isinstance(value, (float, int)):
            raise ValueError(
                f"{field_name} must be numeric."
            )

        value = float(value)

        if (
            minimum is not None
            and value < minimum
        ):
            raise ValueError(
                f"{field_name} must be at least {minimum}."
            )

        if (
            maximum is not None
            and value > maximum
        ):
            raise ValueError(
                f"{field_name} must not exceed {maximum}."
            )

        return value

    # ---------------------------------------------------------
    # Collection Validators
    # ---------------------------------------------------------

    @staticmethod
    def validate_collection(
        values: Sequence[T] | Iterable[T],
        *,
        field_name: str,
        min_items: int | None = None,
        max_items: int | None = None,
    ) -> list[T]:
        """
        Validate iterable length.
        """

        items = list(values)

        if (
            min_items is not None
            and len(items) < min_items
        ):
            raise ValueError(
                f"{field_name} requires at least "
                f"{min_items} item(s)."
            )

        if (
            max_items is not None
            and len(items) > max_items
        ):
            raise ValueError(
                f"{field_name} allows at most "
                f"{max_items} item(s)."
            )

        return items

    @staticmethod
    def ensure_unique(
        values: Sequence[T],
        field_name: str,
    ) -> list[T]:
        """
        Ensure collection contains unique values.
        """

        unique = list(dict.fromkeys(values))

        if len(unique) != len(values):
            raise ValueError(
                f"{field_name} contains duplicate values."
            )

        return unique
    
        # ---------------------------------------------------------
    # Slug Validators
    # ---------------------------------------------------------

    @staticmethod
    def validate_slug(
        value: str,
        *,
        field_name: str = "Slug",
    ) -> str:
        """
        Validate URL-friendly slug.

        Example:
            my-first-note
            project-alpha
        """

        value = BaseValidator.normalize_string(value).lower()

        pattern = r"^[a-z0-9]+(?:-[a-z0-9]+)*$"

        if re.fullmatch(pattern, value) is None:
            raise ValueError(
                f"{field_name} must contain only lowercase "
                "letters, numbers, and hyphens."
            )

        return value

    # ---------------------------------------------------------
    # URL Validators
    # ---------------------------------------------------------

    @staticmethod
    def validate_url(
        value: str,
        *,
        field_name: str = "URL",
    ) -> str:
        """
        Validate HTTP/HTTPS URL.
        """

        value = BaseValidator.ensure_not_blank(
            value=value,
            field_name=field_name,
        )

        parsed = urlparse(value)

        if parsed.scheme not in {"http", "https"}:
            raise ValueError(
                f"{field_name} must start with "
                "http:// or https://."
            )

        if not parsed.netloc:
            raise ValueError(
                f"{field_name} is invalid."
            )

        return value

    # ---------------------------------------------------------
    # Date Validators
    # ---------------------------------------------------------

    @staticmethod
    def validate_date(
        value: date,
        *,
        field_name: str,
    ) -> date:
        """
        Validate date object.
        """

        if not isinstance(value, date):
            raise ValueError(
                f"{field_name} must be a valid date."
            )

        return value

    @staticmethod
    def validate_datetime(
        value: datetime,
        *,
        field_name: str,
    ) -> datetime:
        """
        Validate datetime object.
        """

        if not isinstance(value, datetime):
            raise ValueError(
                f"{field_name} must be a valid datetime."
            )

        return value

    @staticmethod
    def validate_date_order(
        start_date: date | datetime,
        end_date: date | datetime,
        *,
        start_field: str = "Start date",
        end_field: str = "End date",
    ) -> tuple[date | datetime, date | datetime]:
        """
        Ensure end date is after start date.
        """

        if end_date < start_date:
            raise ValueError(
                f"{end_field} must be greater than or equal to "
                f"{start_field}."
            )

        return start_date, end_date

    # ---------------------------------------------------------
    # Boolean Validators
    # ---------------------------------------------------------

    @staticmethod
    def validate_boolean(
        value: Any,
        *,
        field_name: str,
    ) -> bool:
        """
        Validate boolean value.
        """

        if not isinstance(value, bool):
            raise ValueError(
                f"{field_name} must be a boolean."
            )

        return value

    # ---------------------------------------------------------
    # File Validators
    # ---------------------------------------------------------

    @staticmethod
    def validate_file_extension(
        filename: str,
        *,
        allowed_extensions: set[str],
    ) -> str:
        """
        Validate file extension.
        """

        extension = Path(filename).suffix.lower()

        if extension not in allowed_extensions:
            allowed = ", ".join(
                sorted(allowed_extensions)
            )

            raise ValueError(
                f"Unsupported file extension "
                f"'{extension}'. "
                f"Allowed: {allowed}"
            )

        return extension

    @staticmethod
    def validate_mime_type(
        mime_type: str,
        *,
        allowed_types: set[str],
    ) -> str:
        """
        Validate MIME type.
        """

        if mime_type not in allowed_types:
            allowed = ", ".join(
                sorted(allowed_types)
            )

            raise ValueError(
                f"Unsupported MIME type "
                f"'{mime_type}'. "
                f"Allowed: {allowed}"
            )

        return mime_type

    @staticmethod
    def validate_file_size(
        file_size: int,
        *,
        max_size: int,
    ) -> int:
        """
        Validate uploaded file size.

        Parameters
        ----------
        file_size:
            File size in bytes.

        max_size:
            Maximum allowed size in bytes.
        """

        if file_size < 0:
            raise ValueError(
                "File size cannot be negative."
            )

        if file_size > max_size:
            raise ValueError(
                f"File size exceeds the maximum "
                f"allowed limit ({max_size} bytes)."
            )

        return file_size

    @staticmethod
    def validate_path_exists(
        path: str | Path,
    ) -> Path:
        """
        Validate filesystem path exists.
        """

        path = Path(path)

        if not path.exists():
            raise ValueError(
                f"Path '{path}' does not exist."
            )

        return path

    # ---------------------------------------------------------
    # Generic Comparison Helpers
    # ---------------------------------------------------------

    @staticmethod
    def ensure_equal(
        left: Any,
        right: Any,
        *,
        message: str,
    ) -> None:
        """
        Ensure two values are equal.
        """

        if left != right:
            raise ValueError(message)

    @staticmethod
    def ensure_not_equal(
        left: Any,
        right: Any,
        *,
        message: str,
    ) -> None:
        """
        Ensure two values are different.
        """

        if left == right:
            raise ValueError(message)

    @staticmethod
    def ensure_true(
        condition: bool,
        *,
        message: str,
    ) -> None:
        """
        Ensure condition evaluates to True.
        """

        if not condition:
            raise ValueError(message)

    @staticmethod
    def ensure_false(
        condition: bool,
        *,
        message: str,
    ) -> None:
        """
        Ensure condition evaluates to False.
        """

        if condition:
            raise ValueError(message)


__all__ = [
    "BaseValidator",
]