"""
Search validation utilities.

This module provides reusable validation helpers for search, filtering,
sorting, and paginated queries across the Team Productivity Platform.

Responsibilities
----------------
- Search query validation
- Search keyword normalization
- Search length validation
- Sort validation
- Filter validation
- Date range validation
- Pagination integration

Validators are framework-agnostic and raise ValueError.
"""

from __future__ import annotations

from datetime import date
from typing import Any
from typing import Iterable

from app.validators.common import CommonValidator
from app.validators.pagination import PaginationValidator


class SearchValidator(PaginationValidator):
    """
    Collection of reusable search validators.
    """

    DEFAULT_MIN_QUERY_LENGTH = 1
    DEFAULT_MAX_QUERY_LENGTH = 200

    # ---------------------------------------------------------
    # Search Query
    # ---------------------------------------------------------

    @classmethod
    def validate_query(
        cls,
        query: str | None,
    ) -> str:
        """
        Validate search query.
        """

        if query is None:
            return ""

        query = cls.normalize_string(query)

        if not query:
            return ""

        return cls.validate_length(
            query,
            field_name="Search query",
            min_length=cls.DEFAULT_MIN_QUERY_LENGTH,
            max_length=cls.DEFAULT_MAX_QUERY_LENGTH,
        )

    # ---------------------------------------------------------
    # Search Keywords
    # ---------------------------------------------------------

    @classmethod
    def validate_keywords(
        cls,
        keywords: Iterable[str] | None,
        *,
        min_items: int = 1,
        max_items: int = 20,
    ) -> list[str]:
        """
        Validate search keywords.
        """

        if keywords is None:
            return []

        result = [
            cls.validate_query(keyword)
            for keyword in keywords
            if keyword.strip()
        ]

        cls.validate_collection(
            result,
            field_name="Keywords",
            min_items=min_items,
            max_items=max_items,
        )

        cls.ensure_unique(
            result,
            field_name="Keywords",
        )

        return result

    # ---------------------------------------------------------
    # Search Fields
    # ---------------------------------------------------------

    @classmethod
    def validate_search_fields(
        cls,
        fields: Iterable[str] | None,
        *,
        allowed_fields: Iterable[str],
    ) -> list[str]:
        """
        Validate searchable fields.
        """

        if fields is None:
            return list(allowed_fields)

        allowed = set(allowed_fields)

        result: list[str] = []

        for field in fields:
            field = field.strip()

            if field not in allowed:
                raise ValueError(
                    f"'{field}' is not a searchable field."
                )

            result.append(field)

        cls.ensure_unique(
            result,
            field_name="Search fields",
        )

        return result

    # ---------------------------------------------------------
    # Date Range
    # ---------------------------------------------------------

    @classmethod
    def validate_date_range(
        cls,
        start_date: date | None,
        end_date: date | None,
    ) -> tuple[date | None, date | None]:
        """
        Validate search date range.
        """

        if start_date and end_date:
            cls.validate_date_order(
                start_date,
                end_date,
            )

        return (
            start_date,
            end_date,
        )

    # ---------------------------------------------------------
    # Generic Filters
    # ---------------------------------------------------------

    @classmethod
    def validate_filters(
        cls,
        filters: dict[str, Any] | None,
    ) -> dict[str, Any]:
        """
        Validate search filters.
        """

        if filters is None:
            return {}

        return cls.validate_non_empty_mapping(
            filters,
            field_name="Filters",
        )
        
            # ---------------------------------------------------------
    # Category Filters
    # ---------------------------------------------------------

    @classmethod
    def validate_categories(
        cls,
        categories: Iterable[str] | None,
    ) -> list[str]:
        """
        Validate category filters.
        """

        if categories is None:
            return []

        return cls.validate_string_list(
            categories,
            field_name="Categories",
            min_items=1,
            max_items=50,
        )

    # ---------------------------------------------------------
    # Tag Filters
    # ---------------------------------------------------------

    @classmethod
    def validate_tags(
        cls,
        tags: Iterable[str] | None,
    ) -> list[str]:
        """
        Validate tag filters.
        """

        if tags is None:
            return []

        return cls.validate_string_list(
            tags,
            field_name="Tags",
            min_items=1,
            max_items=100,
        )

    # ---------------------------------------------------------
    # Status Filters
    # ---------------------------------------------------------

    @classmethod
    def validate_status(
        cls,
        status: str | None,
        *,
        allowed_statuses: Iterable[str],
    ) -> str | None:
        """
        Validate status filter.
        """

        if status is None:
            return None

        status = status.strip()

        allowed = set(allowed_statuses)

        if status not in allowed:
            raise ValueError(
                f"Status must be one of: "
                f"{', '.join(sorted(allowed))}."
            )

        return status

    # ---------------------------------------------------------
    # Enum Filter
    # ---------------------------------------------------------

    @classmethod
    def validate_enum_filter(
        cls,
        value: str | None,
        *,
        allowed_values: Iterable[str],
        field_name: str,
    ) -> str | None:
        """
        Validate generic enum filter.
        """

        if value is None:
            return None

        value = value.strip()

        allowed = set(allowed_values)

        if value not in allowed:
            raise ValueError(
                f"{field_name} must be one of: "
                f"{', '.join(sorted(allowed))}."
            )

        return value

    # ---------------------------------------------------------
    # Search Payload
    # ---------------------------------------------------------

    @classmethod
    def build_search_payload(
        cls,
        *,
        query: str | None,
        page: int | None,
        page_size: int | None,
        sort_by: str | None,
        sort_direction: str | None,
        allowed_sort_fields: Iterable[str],
        default_sort_field: str = "created_at",
    ) -> dict[str, Any]:
        """
        Build validated search payload.
        """

        pagination = cls.validate_pagination(
            page=page,
            page_size=page_size,
            sort_by=sort_by,
            sort_direction=sort_direction,
            allowed_sort_fields=allowed_sort_fields,
            default_sort_field=default_sort_field,
        )

        pagination["query"] = cls.validate_query(query)

        return pagination

    # ---------------------------------------------------------
    # Advanced Search Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_search_request(
        cls,
        *,
        query: str | None = None,
        keywords: Iterable[str] | None = None,
        filters: dict[str, Any] | None = None,
        page: int | None = None,
        page_size: int | None = None,
        sort_by: str | None = None,
        sort_direction: str | None = None,
        allowed_sort_fields: Iterable[str] = (),
        default_sort_field: str = "created_at",
    ) -> dict[str, Any]:
        """
        Validate complete search request.
        """

        payload = cls.build_search_payload(
            query=query,
            page=page,
            page_size=page_size,
            sort_by=sort_by,
            sort_direction=sort_direction,
            allowed_sort_fields=allowed_sort_fields,
            default_sort_field=default_sort_field,
        )

        payload["keywords"] = cls.validate_keywords(
            keywords
        )

        payload["filters"] = cls.validate_filters(
            filters
        )

        return payload

    # ---------------------------------------------------------
    # Utility
    # ---------------------------------------------------------

    @classmethod
    def is_empty_query(
        cls,
        query: str | None,
    ) -> bool:
        """
        Check whether search query is empty.
        """

        return cls.validate_query(query) == ""

    @classmethod
    def has_filters(
        cls,
        filters: dict[str, Any] | None,
    ) -> bool:
        """
        Check whether filters exist.
        """

        return bool(filters)

    @classmethod
    def is_valid(
        cls,
        *,
        query: str | None,
        page: int | None,
        page_size: int | None,
    ) -> bool:
        """
        Validate search request without raising exceptions.
        """

        try:
            cls.validate_query(query)
            cls.validate_page(page)
            cls.validate_page_size(page_size)
            return True
        except ValueError:
            return False


__all__ = [
    "SearchValidator",
]