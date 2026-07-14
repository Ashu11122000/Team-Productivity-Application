"""
Tag validation utilities.

This module contains validation helpers for tag-related operations.

Responsibilities
----------------
- Tag name validation
- Slug validation
- Description validation
- Color validation
- UUID validation
- Parent tag validation
- Collection validation
- Search keyword validation

Validators remain framework-agnostic and raise only ValueError.
"""

from __future__ import annotations

from typing import Iterable
from uuid import UUID

from app.validators.common import CommonValidator


class TagValidator(CommonValidator):
    """
    Validator for tag-related data.
    """

    DEFAULT_NAME_MIN_LENGTH = 2
    DEFAULT_NAME_MAX_LENGTH = 100

    DEFAULT_DESCRIPTION_MAX_LENGTH = 500

    DEFAULT_SLUG_MIN_LENGTH = 2
    DEFAULT_SLUG_MAX_LENGTH = 120

    DEFAULT_MAX_TAGS = 100

    # ---------------------------------------------------------
    # Name
    # ---------------------------------------------------------

    @classmethod
    def validate_name(
        cls,
        value: str,
    ) -> str:
        """
        Validate tag name.
        """

        return cls.validate_title(
            value,
            field_name="Tag name",
            min_length=cls.DEFAULT_NAME_MIN_LENGTH,
            max_length=cls.DEFAULT_NAME_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Slug
    # ---------------------------------------------------------

    @classmethod
    def validate_slug(
        cls,
        value: str,
    ) -> str:
        """
        Validate tag slug.
        """

        value = cls.validate_length(
            value,
            field_name="Tag slug",
            min_length=cls.DEFAULT_SLUG_MIN_LENGTH,
            max_length=cls.DEFAULT_SLUG_MAX_LENGTH,
        )

        return super().validate_slug(
            value,
            field_name="Tag slug",
        )

    # ---------------------------------------------------------
    # Description
    # ---------------------------------------------------------

    @classmethod
    def validate_description(
        cls,
        value: str,
    ) -> str:
        """
        Validate tag description.
        """

        return super().validate_description(
            value,
            field_name="Tag description",
            max_length=cls.DEFAULT_DESCRIPTION_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Color
    # ---------------------------------------------------------

    @classmethod
    def validate_color(
        cls,
        value: str,
    ) -> str:
        """
        Validate tag color.
        """

        return cls.validate_hex_color(
            value,
            field_name="Tag color",
        )

    # ---------------------------------------------------------
    # UUIDs
    # ---------------------------------------------------------

    @classmethod
    def validate_tag_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate tag UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Tag ID",
        )

    @classmethod
    def validate_parent_tag_id(
        cls,
        value: UUID | str | None,
    ) -> UUID | None:
        """
        Validate optional parent tag UUID.
        """

        if value is None:
            return None

        return cls.validate_uuid(
            value,
            field_name="Parent tag ID",
        )

    # ---------------------------------------------------------
    # Collections
    # ---------------------------------------------------------

    @classmethod
    def validate_tag_ids(
        cls,
        values: Iterable[UUID | str],
    ) -> list[UUID]:
        """
        Validate collection of tag IDs.
        """

        return cls.validate_uuid_list(
            values,
            field_name="Tag IDs",
            min_items=1,
        )

    @classmethod
    def validate_tag_names(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate collection of tag names.
        """

        names = [
            cls.validate_name(name)
            for name in values
        ]

        cls.validate_collection(
            names,
            field_name="Tag names",
            min_items=1,
            max_items=cls.DEFAULT_MAX_TAGS,
        )

        cls.ensure_unique(
            names,
            field_name="Tag names",
        )

        return names
    
        # ---------------------------------------------------------
    # Keywords
    # ---------------------------------------------------------

    @classmethod
    def validate_keywords(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate tag keywords.
        """

        return super().validate_keywords(
            values,
            min_items=1,
            max_items=25,
            max_length=50,
        )

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    @classmethod
    def validate_search_query(
        cls,
        value: str,
    ) -> str:
        """
        Validate tag search query.
        """

        return cls.validate_length(
            cls.normalize_string(value),
            field_name="Search query",
            min_length=1,
            max_length=255,
        )

    # ---------------------------------------------------------
    # Generic Lists
    # ---------------------------------------------------------

    @classmethod
    def validate_slug_list(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate collection of tag slugs.
        """

        slugs = [
            cls.validate_slug(slug)
            for slug in values
        ]

        cls.validate_collection(
            slugs,
            field_name="Tag slugs",
            min_items=1,
            max_items=cls.DEFAULT_MAX_TAGS,
        )

        cls.ensure_unique(
            slugs,
            field_name="Tag slugs",
        )

        return slugs

    @classmethod
    def validate_colors(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate collection of tag colors.
        """

        colors = [
            cls.validate_color(color)
            for color in values
        ]

        cls.validate_collection(
            colors,
            field_name="Tag colors",
            min_items=1,
            max_items=cls.DEFAULT_MAX_TAGS,
        )

        cls.ensure_unique(
            colors,
            field_name="Tag colors",
        )

        return colors

    # ---------------------------------------------------------
    # Payload Helpers
    # ---------------------------------------------------------

    @classmethod
    def validate_create_payload(
        cls,
        *,
        name: str,
        slug: str,
        description: str = "",
        color: str = "#3B82F6",
        parent_tag_id: UUID | str | None = None,
    ) -> dict[str, object]:
        """
        Validate tag creation payload.
        """

        return {
            "name": cls.validate_name(name),
            "slug": cls.validate_slug(slug),
            "description": cls.validate_description(
                description
            ),
            "color": cls.validate_color(color),
            "parent_tag_id": cls.validate_parent_tag_id(
                parent_tag_id
            ),
        }

    @classmethod
    def validate_update_payload(
        cls,
        *,
        name: str | None = None,
        slug: str | None = None,
        description: str | None = None,
        color: str | None = None,
        parent_tag_id: UUID | str | None = None,
    ) -> dict[str, object]:
        """
        Validate partial tag update payload.
        """

        payload: dict[str, object] = {}

        if name is not None:
            payload["name"] = cls.validate_name(name)

        if slug is not None:
            payload["slug"] = cls.validate_slug(slug)

        if description is not None:
            payload["description"] = (
                cls.validate_description(description)
            )

        if color is not None:
            payload["color"] = cls.validate_color(color)

        if parent_tag_id is not None:
            payload["parent_tag_id"] = (
                cls.validate_parent_tag_id(
                    parent_tag_id
                )
            )

        return payload

    # ---------------------------------------------------------
    # Normalization Helpers
    # ---------------------------------------------------------

    @classmethod
    def normalize_name(
        cls,
        value: str,
    ) -> str:
        """
        Normalize a tag name.
        """

        return cls.normalize_string(value)

    @classmethod
    def normalize_slug(
        cls,
        value: str,
    ) -> str:
        """
        Normalize a tag slug.
        """

        return cls.validate_slug(
            cls.normalize_string(value).lower()
        )

    @classmethod
    def normalize_keywords(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Normalize keyword collection.
        """

        return [
            cls.normalize_string(keyword)
            for keyword in values
        ]


__all__ = [
    "TagValidator",
]