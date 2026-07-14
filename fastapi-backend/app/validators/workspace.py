"""
Workspace validation utilities.

This module contains validation helpers for workspace-related operations.

Responsibilities
----------------
- Workspace name validation
- Slug validation
- Description validation
- Color validation
- Logo URL validation
- Website URL validation
- UUID validation
- Member collection validation
- Visibility validation
- Search validation

Validators remain framework-agnostic and raise only ValueError.
"""

from __future__ import annotations

from enum import Enum
from typing import Any
from typing import Iterable
from uuid import UUID

from app.validators.common import CommonValidator


class WorkspaceValidator(CommonValidator):
    """
    Validator for workspace-related data.
    """

    DEFAULT_NAME_MIN_LENGTH = 2
    DEFAULT_NAME_MAX_LENGTH = 120

    DEFAULT_SLUG_MIN_LENGTH = 2
    DEFAULT_SLUG_MAX_LENGTH = 120

    DEFAULT_DESCRIPTION_MAX_LENGTH = 5000

    DEFAULT_MAX_MEMBERS = 1000

    DEFAULT_MAX_KEYWORDS = 50

    # ---------------------------------------------------------
    # Name
    # ---------------------------------------------------------

    @classmethod
    def validate_name(
        cls,
        value: str,
    ) -> str:
        """
        Validate workspace name.
        """

        return cls.validate_title(
            value,
            field_name="Workspace name",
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
        Validate workspace slug.
        """

        value = cls.validate_length(
            value,
            field_name="Workspace slug",
            min_length=cls.DEFAULT_SLUG_MIN_LENGTH,
            max_length=cls.DEFAULT_SLUG_MAX_LENGTH,
        )

        return super().validate_slug(
            value,
            field_name="Workspace slug",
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
        Validate workspace description.
        """

        return super().validate_description(
            value,
            field_name="Workspace description",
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
        Validate workspace color.
        """

        return cls.validate_hex_color(
            value,
            field_name="Workspace color",
        )

    # ---------------------------------------------------------
    # URLs
    # ---------------------------------------------------------

    @classmethod
    def validate_logo_url(
        cls,
        value: str,
    ) -> str:
        """
        Validate workspace logo URL.
        """

        return cls.validate_url(
            value,
            field_name="Workspace logo URL",
        )

    @classmethod
    def validate_website_url(
        cls,
        value: str,
    ) -> str:
        """
        Validate workspace website URL.
        """

        return cls.validate_url(
            value,
            field_name="Workspace website URL",
        )

    # ---------------------------------------------------------
    # UUID Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_workspace_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate workspace UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Workspace ID",
        )

    @classmethod
    def validate_owner_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate workspace owner UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Owner ID",
        )

    @classmethod
    def validate_member_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate member UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Member ID",
        )

    # ---------------------------------------------------------
    # Collections
    # ---------------------------------------------------------

    @classmethod
    def validate_member_ids(
        cls,
        values: Iterable[UUID | str],
    ) -> list[UUID]:
        """
        Validate member UUID collection.
        """

        members = cls.validate_uuid_list(
            values,
            field_name="Workspace members",
            min_items=1,
        )

        cls.validate_collection(
            members,
            field_name="Workspace members",
            min_items=1,
            max_items=cls.DEFAULT_MAX_MEMBERS,
        )

        return members

    @classmethod
    def validate_workspace_ids(
        cls,
        values: Iterable[UUID | str],
    ) -> list[UUID]:
        """
        Validate workspace UUID collection.
        """

        return cls.validate_uuid_list(
            values,
            field_name="Workspace IDs",
            min_items=1,
        )

    # ---------------------------------------------------------
    # Visibility
    # ---------------------------------------------------------

    @classmethod
    def validate_visibility(
        cls,
        value: Any,
        *,
        enum_class: type[Enum],
    ) -> Enum:
        """
        Validate workspace visibility enum.
        """

        return cls.validate_enum(
            value,
            enum_class=enum_class,
            field_name="Workspace visibility",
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
        Validate workspace search query.
        """

        return cls.validate_length(
            cls.normalize_string(value),
            field_name="Search query",
            min_length=1,
            max_length=255,
        )

    # ---------------------------------------------------------
    # Keywords
    # ---------------------------------------------------------

    @classmethod
    def validate_keywords(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate workspace keywords.
        """

        return super().validate_keywords(
            values,
            min_items=1,
            max_items=cls.DEFAULT_MAX_KEYWORDS,
            max_length=50,
        )
        
            # ---------------------------------------------------------
    # Settings
    # ---------------------------------------------------------

    @classmethod
    def validate_settings(
        cls,
        settings: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Validate workspace settings mapping.
        """

        return cls.validate_non_empty_mapping(
            settings,
            field_name="Workspace settings",
        )

    # ---------------------------------------------------------
    # Payload Helpers
    # ---------------------------------------------------------

    @classmethod
    def validate_create_payload(
        cls,
        *,
        name: str,
        slug: str,
        owner_id: UUID | str,
        description: str = "",
        color: str = "#3B82F6",
        logo_url: str | None = None,
        website_url: str | None = None,
        member_ids: Iterable[UUID | str] | None = None,
        settings: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Validate workspace creation payload.
        """

        payload: dict[str, Any] = {
            "name": cls.validate_name(name),
            "slug": cls.validate_slug(slug),
            "owner_id": cls.validate_owner_id(owner_id),
            "description": cls.validate_description(
                description,
            ),
            "color": cls.validate_color(color),
        }

        if logo_url is not None:
            payload["logo_url"] = cls.validate_logo_url(
                logo_url,
            )

        if website_url is not None:
            payload["website_url"] = (
                cls.validate_website_url(
                    website_url,
                )
            )

        if member_ids is not None:
            payload["member_ids"] = (
                cls.validate_member_ids(
                    member_ids,
                )
            )

        if settings is not None:
            payload["settings"] = (
                cls.validate_settings(
                    settings,
                )
            )

        return payload

    @classmethod
    def validate_update_payload(
        cls,
        *,
        name: str | None = None,
        slug: str | None = None,
        description: str | None = None,
        color: str | None = None,
        logo_url: str | None = None,
        website_url: str | None = None,
        owner_id: UUID | str | None = None,
        member_ids: Iterable[UUID | str] | None = None,
        settings: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Validate partial workspace update payload.
        """

        payload: dict[str, Any] = {}

        if name is not None:
            payload["name"] = cls.validate_name(name)

        if slug is not None:
            payload["slug"] = cls.validate_slug(slug)

        if description is not None:
            payload["description"] = (
                cls.validate_description(
                    description,
                )
            )

        if color is not None:
            payload["color"] = cls.validate_color(
                color,
            )

        if logo_url is not None:
            payload["logo_url"] = (
                cls.validate_logo_url(
                    logo_url,
                )
            )

        if website_url is not None:
            payload["website_url"] = (
                cls.validate_website_url(
                    website_url,
                )
            )

        if owner_id is not None:
            payload["owner_id"] = (
                cls.validate_owner_id(
                    owner_id,
                )
            )

        if member_ids is not None:
            payload["member_ids"] = (
                cls.validate_member_ids(
                    member_ids,
                )
            )

        if settings is not None:
            payload["settings"] = (
                cls.validate_settings(
                    settings,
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
        Normalize workspace name.
        """

        return cls.normalize_string(value)

    @classmethod
    def normalize_slug(
        cls,
        value: str,
    ) -> str:
        """
        Normalize workspace slug.
        """

        return cls.validate_slug(
            cls.normalize_string(value).lower(),
        )

    @classmethod
    def normalize_keywords(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Normalize workspace keywords.
        """

        return [
            cls.normalize_string(keyword)
            for keyword in values
        ]

    # ---------------------------------------------------------
    # Generic Helpers
    # ---------------------------------------------------------

    @classmethod
    def validate_identifier(
        cls,
        value: str,
    ) -> str:
        """
        Validate workspace identifier.
        """

        return super().validate_identifier(
            value,
            field_name="Workspace identifier",
            min_length=2,
            max_length=100,
        )

    @classmethod
    def validate_workspace_names(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate collection of workspace names.
        """

        names = [
            cls.validate_name(name)
            for name in values
        ]

        cls.validate_collection(
            names,
            field_name="Workspace names",
            min_items=1,
            max_items=100,
        )

        cls.ensure_unique(
            names,
            field_name="Workspace names",
        )

        return names


__all__ = [
    "WorkspaceValidator",
]

