"""
Pagination validation utilities.

This module provides reusable validation helpers for paginated API
requests throughout the Team Productivity Platform.

Responsibilities
----------------
- Page validation
- Page size validation
- Offset validation
- Limit validation
- Sorting validation
- Pagination normalization

Validators are framework-agnostic and raise ValueError.
"""

from __future__ import annotations

from typing import Iterable

from app.validators.common import CommonValidator


class PaginationValidator(CommonValidator):
    """
    Collection of reusable pagination validators.
    """

    DEFAULT_PAGE = 1
    DEFAULT_PAGE_SIZE = 20

    MIN_PAGE = 1
    MIN_PAGE_SIZE = 1

    MAX_PAGE_SIZE = 100

    # ---------------------------------------------------------
    # Page
    # ---------------------------------------------------------

    @classmethod
    def validate_page(
        cls,
        page: int | None,
    ) -> int:
        """
        Validate page number.
        """

        if page is None:
            return cls.DEFAULT_PAGE

        return cls.validate_integer(
            page,
            field_name="Page",
            minimum=cls.MIN_PAGE,
        )

    # ---------------------------------------------------------
    # Page Size
    # ---------------------------------------------------------

    @classmethod
    def validate_page_size(
        cls,
        page_size: int | None,
    ) -> int:
        """
        Validate page size.
        """

        if page_size is None:
            return cls.DEFAULT_PAGE_SIZE

        return cls.validate_integer(
            page_size,
            field_name="Page size",
            minimum=cls.MIN_PAGE_SIZE,
            maximum=cls.MAX_PAGE_SIZE,
        )

    # ---------------------------------------------------------
    # Offset
    # ---------------------------------------------------------

    @classmethod
    def validate_offset(
        cls,
        offset: int | None,
    ) -> int:
        """
        Validate offset.
        """

        if offset is None:
            return 0

        return cls.validate_integer(
            offset,
            field_name="Offset",
            minimum=0,
        )

    # ---------------------------------------------------------
    # Limit
    # ---------------------------------------------------------

    @classmethod
    def validate_limit(
        cls,
        limit: int | None,
    ) -> int:
        """
        Validate limit.
        """

        if limit is None:
            return cls.DEFAULT_PAGE_SIZE

        return cls.validate_integer(
            limit,
            field_name="Limit",
            minimum=1,
            maximum=cls.MAX_PAGE_SIZE,
        )

    # ---------------------------------------------------------
    # Sort Direction
    # ---------------------------------------------------------

    @classmethod
    def validate_sort_direction(
        cls,
        direction: str | None,
    ) -> str:
        """
        Validate sorting direction.
        """

        if direction is None:
            return "desc"

        direction = direction.strip().lower()

        allowed = {
            "asc",
            "desc",
        }

        if direction not in allowed:
            raise ValueError(
                "Sort direction must be either "
                "'asc' or 'desc'."
            )

        return direction

    # ---------------------------------------------------------
    # Sort Field
    # ---------------------------------------------------------

    @classmethod
    def validate_sort_field(
        cls,
        field: str | None,
        *,
        allowed_fields: Iterable[str],
        default: str,
    ) -> str:
        """
        Validate sortable field.
        """

        if field is None:
            return default

        field = field.strip()

        allowed = set(allowed_fields)

        if field not in allowed:
            raise ValueError(
                f"Sort field must be one of: "
                f"{', '.join(sorted(allowed))}."
            )

        return field
    
        # ---------------------------------------------------------
    # Cursor Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_cursor(
        cls,
        cursor: str | None,
    ) -> str | None:
        """
        Validate pagination cursor.

        Cursor pagination is useful for infinite scrolling.
        """

        if cursor is None:
            return None

        cursor = cursor.strip()

        if not cursor:
            raise ValueError(
                "Cursor cannot be empty."
            )

        return cursor

    # ---------------------------------------------------------
    # Offset Calculation
    # ---------------------------------------------------------

    @classmethod
    def calculate_offset(
        cls,
        page: int,
        page_size: int,
    ) -> int:
        """
        Calculate SQL offset.
        """

        page = cls.validate_page(page)

        page_size = cls.validate_page_size(
            page_size
        )

        return (page - 1) * page_size

    # ---------------------------------------------------------
    # Total Pages
    # ---------------------------------------------------------

    @staticmethod
    def calculate_total_pages(
        *,
        total_items: int,
        page_size: int,
    ) -> int:
        """
        Calculate total number of pages.
        """

        if total_items < 0:
            raise ValueError(
                "Total items cannot be negative."
            )

        if page_size <= 0:
            raise ValueError(
                "Page size must be greater than zero."
            )

        if total_items == 0:
            return 0

        return (
            total_items + page_size - 1
        ) // page_size

    # ---------------------------------------------------------
    # Previous Page
    # ---------------------------------------------------------

    @classmethod
    def previous_page(
        cls,
        page: int,
    ) -> int | None:
        """
        Get previous page number.
        """

        page = cls.validate_page(page)

        if page <= 1:
            return None

        return page - 1

    # ---------------------------------------------------------
    # Next Page
    # ---------------------------------------------------------

    @staticmethod
    def next_page(
        *,
        page: int,
        total_pages: int,
    ) -> int | None:
        """
        Get next page number.
        """

        if page < total_pages:
            return page + 1

        return None

    # ---------------------------------------------------------
    # Pagination Metadata
    # ---------------------------------------------------------

    @classmethod
    def build_metadata(
        cls,
        *,
        page: int,
        page_size: int,
        total_items: int,
    ) -> dict[str, int | bool | None]:
        """
        Build pagination metadata.
        """

        page = cls.validate_page(page)

        page_size = cls.validate_page_size(
            page_size
        )

        total_pages = cls.calculate_total_pages(
            total_items=total_items,
            page_size=page_size,
        )

        return {
            "page": page,
            "page_size": page_size,
            "total_items": total_items,
            "total_pages": total_pages,
            "has_previous": page > 1,
            "has_next": page < total_pages,
            "previous_page": cls.previous_page(
                page
            ),
            "next_page": cls.next_page(
                page=page,
                total_pages=total_pages,
            ),
        }

    # ---------------------------------------------------------
    # Complete Pagination Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_pagination(
        cls,
        *,
        page: int | None = None,
        page_size: int | None = None,
        sort_by: str | None = None,
        sort_direction: str | None = None,
        allowed_sort_fields: Iterable[str] = (),
        default_sort_field: str = "created_at",
    ) -> dict[str, int | str]:
        """
        Validate complete pagination request.
        """

        page = cls.validate_page(page)

        page_size = cls.validate_page_size(
            page_size
        )

        sort_direction = cls.validate_sort_direction(
            sort_direction
        )

        sort_by = cls.validate_sort_field(
            sort_by,
            allowed_fields=allowed_sort_fields,
            default=default_sort_field,
        )

        return {
            "page": page,
            "page_size": page_size,
            "offset": cls.calculate_offset(
                page,
                page_size,
            ),
            "limit": page_size,
            "sort_by": sort_by,
            "sort_direction": sort_direction,
        }

    # ---------------------------------------------------------
    # Utility
    # ---------------------------------------------------------

    @classmethod
    def is_valid(
        cls,
        *,
        page: int | None,
        page_size: int | None,
    ) -> bool:
        """
        Check whether pagination parameters are valid.
        """

        try:
            cls.validate_page(page)
            cls.validate_page_size(page_size)
            return True
        except ValueError:
            return False


__all__ = [
    "PaginationValidator",
]