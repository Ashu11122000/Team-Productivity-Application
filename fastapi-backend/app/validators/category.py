"""
Category validation utilities.

This module provides reusable validation helpers for category-related
operations throughout the Team Productivity Platform.

Responsibilities
----------------
- Category name validation
- Slug validation
- Description validation
- Color validation
- Icon validation
- Parent category validation
"""

from __future__ import annotations

from uuid import UUID

from app.validators.common import CommonValidator


class CategoryValidator(CommonValidator):
    """
    Collection of reusable category validation helpers.
    """

    DEFAULT_NAME_MIN_LENGTH = 2
    DEFAULT_NAME_MAX_LENGTH = 100

    DEFAULT_DESCRIPTION_MAX_LENGTH = 500

    DEFAULT_ICON_MAX_LENGTH = 100

    # ---------------------------------------------------------
    # Name
    # ---------------------------------------------------------

    @classmethod
    def validate_name(
        cls,
        name: str,
    ) -> str:
        """
        Validate category name.
        """

        return super().validate_name(
            name,
            field_name="Category name",
            min_length=cls.DEFAULT_NAME_MIN_LENGTH,
            max_length=cls.DEFAULT_NAME_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Slug
    # ---------------------------------------------------------

    @classmethod
    def validate_slug(
        cls,
        slug: str | None,
    ) -> str:
        """
        Validate category slug.
        """

        if slug is None:
            return ""

        return super().validate_slug(
            slug,
            field_name="Category slug",
        )

    # ---------------------------------------------------------
    # Description
    # ---------------------------------------------------------

    @classmethod
    def validate_description(
        cls,
        description: str | None,
    ) -> str:
        """
        Validate category description.
        """

        if description is None:
            return ""

        return super().validate_description(
            description,
            field_name="Category description",
            max_length=cls.DEFAULT_DESCRIPTION_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Color
    # ---------------------------------------------------------

    @classmethod
    def validate_color(
        cls,
        color: str | None,
    ) -> str:
        """
        Validate category color.
        """

        if color is None:
            return "#FFFFFF"

        return cls.validate_hex_color(color)

    # ---------------------------------------------------------
    # Icon
    # ---------------------------------------------------------

    @classmethod
    def validate_icon(
        cls,
        icon: str | None,
    ) -> str:
        """
        Validate icon identifier.

        Example:
            folder
            notebook
            briefcase
        """

        if icon is None:
            return ""

        return cls.validate_length(
            icon,
            field_name="Category icon",
            min_length=1,
            max_length=cls.DEFAULT_ICON_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Parent Category
    # ---------------------------------------------------------

    @classmethod
    def validate_parent_id(
        cls,
        parent_id: UUID | str | None,
    ) -> UUID | None:
        """
        Validate parent category identifier.
        """

        if parent_id is None:
            return None

        return cls.validate_uuid(
            parent_id,
            field_name="Parent category",
        )

    # ---------------------------------------------------------
    # Sort Order
    # ---------------------------------------------------------

    @classmethod
    def validate_sort_order(
        cls,
        sort_order: int | None,
    ) -> int:
        """
        Validate category sort order.
        """

        if sort_order is None:
            return 0

        return cls.validate_integer(
            sort_order,
            field_name="Sort order",
            minimum=0,
            maximum=100_000,
        )
        
            # ---------------------------------------------------------
    # Active Flag
    # ---------------------------------------------------------

    @classmethod
    def validate_is_active(
        cls,
        is_active: bool,
    ) -> bool:
        """
        Validate active flag.
        """

        return cls.validate_boolean(
            is_active,
            field_name="Active",
        )

    # ---------------------------------------------------------
    # System Category
    # ---------------------------------------------------------

    @classmethod
    def validate_is_system(
        cls,
        is_system: bool,
    ) -> bool:
        """
        Validate system category flag.
        """

        return cls.validate_boolean(
            is_system,
            field_name="System category",
        )

    # ---------------------------------------------------------
    # Visibility
    # ---------------------------------------------------------

    @classmethod
    def validate_visibility(
        cls,
        visibility: str,
        *,
        allowed_values: set[str],
    ) -> str:
        """
        Validate category visibility.
        """

        visibility = cls.normalize_string(
            visibility
        ).lower()

        allowed = {
            value.lower()
            for value in allowed_values
        }

        if visibility not in allowed:
            raise ValueError(
                "Invalid category visibility."
            )

        return visibility

    # ---------------------------------------------------------
    # Display Order
    # ---------------------------------------------------------

    @classmethod
    def validate_display_order(
        cls,
        display_order: int | None,
    ) -> int:
        """
        Validate display order.
        """

        if display_order is None:
            return 0

        return cls.validate_integer(
            display_order,
            field_name="Display order",
            minimum=0,
            maximum=1_000_000,
        )

    # ---------------------------------------------------------
    # Metadata
    # ---------------------------------------------------------

    @classmethod
    def validate_metadata(
        cls,
        metadata: dict | None,
    ) -> dict:
        """
        Validate metadata dictionary.
        """

        if metadata is None:
            return {}

        return cls.validate_non_empty_mapping(
            metadata,
            field_name="Metadata",
        )

    # ---------------------------------------------------------
    # Complete Category Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_category(
        cls,
        *,
        name: str,
        slug: str | None = None,
        description: str | None = None,
        color: str | None = None,
        icon: str | None = None,
        parent_id: UUID | str | None = None,
        sort_order: int | None = None,
        display_order: int | None = None,
        visibility: str,
        allowed_visibility: set[str],
        is_active: bool = True,
        is_system: bool = False,
        metadata: dict | None = None,
    ) -> dict[str, object]:
        """
        Validate complete category payload.
        """

        return {
            "name": cls.validate_name(name),
            "slug": cls.validate_slug(slug),
            "description": cls.validate_description(
                description
            ),
            "color": cls.validate_color(color),
            "icon": cls.validate_icon(icon),
            "parent_id": cls.validate_parent_id(
                parent_id
            ),
            "sort_order": cls.validate_sort_order(
                sort_order
            ),
            "display_order": cls.validate_display_order(
                display_order
            ),
            "visibility": cls.validate_visibility(
                visibility,
                allowed_values=allowed_visibility,
            ),
            "is_active": cls.validate_is_active(
                is_active
            ),
            "is_system": cls.validate_is_system(
                is_system
            ),
            "metadata": cls.validate_metadata(
                metadata
            ),
        }

    # ---------------------------------------------------------
    # Utility
    # ---------------------------------------------------------

    @classmethod
    def is_valid(
        cls,
        *,
        name: str,
    ) -> bool:
        """
        Validate category without raising exceptions.
        """

        try:
            cls.validate_name(name)
            return True
        except ValueError:
            return False


__all__ = [
    "CategoryValidator",
]
