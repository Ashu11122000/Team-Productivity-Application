"""
Project validation utilities.

This module contains validation helpers for project-related operations.

Responsibilities
----------------
- Project name validation
- Slug validation
- Description validation
- Color validation
- Logo URL validation
- Website URL validation
- UUID validation
- Team validation
- Workspace validation
- Owner validation
- Member validation
- Project visibility validation
- Search validation

Validators remain framework-agnostic and raise only ValueError.
"""

from __future__ import annotations

from enum import Enum
from typing import Any
from typing import Iterable
from uuid import UUID

from app.validators.common import CommonValidator


class ProjectValidator(CommonValidator):
    """
    Validator for project-related data.
    """

    DEFAULT_NAME_MIN_LENGTH = 2
    DEFAULT_NAME_MAX_LENGTH = 150

    DEFAULT_SLUG_MIN_LENGTH = 2
    DEFAULT_SLUG_MAX_LENGTH = 150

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
        Validate project name.
        """

        return cls.validate_title(
            value,
            field_name="Project name",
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
        Validate project slug.
        """

        value = cls.validate_length(
            value,
            field_name="Project slug",
            min_length=cls.DEFAULT_SLUG_MIN_LENGTH,
            max_length=cls.DEFAULT_SLUG_MAX_LENGTH,
        )

        return super().validate_slug(
            value,
            field_name="Project slug",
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
        Validate project description.
        """

        return super().validate_description(
            value,
            field_name="Project description",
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
        Validate project color.
        """

        return cls.validate_hex_color(
            value,
            field_name="Project color",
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
        Validate project logo URL.
        """

        return cls.validate_url(
            value,
            field_name="Project logo URL",
        )

    @classmethod
    def validate_website_url(
        cls,
        value: str,
    ) -> str:
        """
        Validate project website URL.
        """

        return cls.validate_url(
            value,
            field_name="Project website URL",
        )

    # ---------------------------------------------------------
    # UUID Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_project_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate project UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Project ID",
        )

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
    def validate_team_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate team UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Team ID",
        )

    @classmethod
    def validate_owner_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate project owner UUID.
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
            field_name="Project members",
            min_items=1,
        )

        cls.validate_collection(
            members,
            field_name="Project members",
            min_items=1,
            max_items=cls.DEFAULT_MAX_MEMBERS,
        )

        return members

    @classmethod
    def validate_project_ids(
        cls,
        values: Iterable[UUID | str],
    ) -> list[UUID]:
        """
        Validate project UUID collection.
        """

        return cls.validate_uuid_list(
            values,
            field_name="Project IDs",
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
        Validate project visibility.
        """

        return cls.validate_enum(
            value,
            enum_class=enum_class,
            field_name="Project visibility",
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
        Validate project search query.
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
        Validate project keywords.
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
        Validate project settings mapping.
        """

        return cls.validate_non_empty_mapping(
            settings,
            field_name="Project settings",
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
        workspace_id: UUID | str,
        team_id: UUID | str,
        owner_id: UUID | str,
        description: str = "",
        color: str = "#3B82F6",
        logo_url: str | None = None,
        website_url: str | None = None,
        member_ids: Iterable[UUID | str] | None = None,
        settings: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Validate project creation payload.
        """

        payload: dict[str, Any] = {
            "name": cls.validate_name(name),
            "slug": cls.validate_slug(slug),
            "workspace_id": cls.validate_workspace_id(
                workspace_id,
            ),
            "team_id": cls.validate_team_id(
                team_id,
            ),
            "owner_id": cls.validate_owner_id(
                owner_id,
            ),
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
        workspace_id: UUID | str | None = None,
        team_id: UUID | str | None = None,
        owner_id: UUID | str | None = None,
        member_ids: Iterable[UUID | str] | None = None,
        settings: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Validate partial project update payload.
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

        if workspace_id is not None:
            payload["workspace_id"] = (
                cls.validate_workspace_id(
                    workspace_id,
                )
            )

        if team_id is not None:
            payload["team_id"] = (
                cls.validate_team_id(
                    team_id,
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
        Normalize project name.
        """

        return cls.normalize_string(value)

    @classmethod
    def normalize_slug(
        cls,
        value: str,
    ) -> str:
        """
        Normalize project slug.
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
        Normalize project keywords.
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
        Validate project identifier.
        """

        return super().validate_identifier(
            value,
            field_name="Project identifier",
            min_length=2,
            max_length=100,
        )

    @classmethod
    def validate_project_names(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate collection of project names.
        """

        names = [
            cls.validate_name(name)
            for name in values
        ]

        cls.validate_collection(
            names,
            field_name="Project names",
            min_items=1,
            max_items=100,
        )

        cls.ensure_unique(
            names,
            field_name="Project names",
        )

        return names


__all__ = [
    "ProjectValidator",
]