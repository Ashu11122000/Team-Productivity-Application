"""
Note validation utilities.

This module provides reusable validation helpers for note-related
operations throughout the Team Productivity Platform.

Responsibilities
----------------
- Note title validation
- Note content validation
- Summary validation
- Slug validation
- Visibility validation
- Status validation
- Color validation

Validators remain framework-agnostic and raise ValueError.
"""

from __future__ import annotations

from datetime import datetime
from typing import Iterable

from app.validators.common import CommonValidator


class NoteValidator(CommonValidator):
    """
    Collection of reusable note validation helpers.
    """

    DEFAULT_TITLE_MIN_LENGTH = 3
    DEFAULT_TITLE_MAX_LENGTH = 200

    DEFAULT_CONTENT_MAX_LENGTH = 100_000

    DEFAULT_SUMMARY_MAX_LENGTH = 500

    # ---------------------------------------------------------
    # Title
    # ---------------------------------------------------------

    @classmethod
    def validate_title(
        cls,
        title: str,
    ) -> str:
        """
        Validate note title.
        """

        return super().validate_title(
            title,
            field_name="Note title",
            min_length=cls.DEFAULT_TITLE_MIN_LENGTH,
            max_length=cls.DEFAULT_TITLE_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Content
    # ---------------------------------------------------------

    @classmethod
    def validate_content(
        cls,
        content: str,
    ) -> str:
        """
        Validate note content.
        """

        content = cls.ensure_not_blank(
            content,
            field_name="Note content",
        )

        if len(content) > cls.DEFAULT_CONTENT_MAX_LENGTH:
            raise ValueError(
                "Note content exceeds the maximum allowed length."
            )

        return content

    # ---------------------------------------------------------
    # Summary
    # ---------------------------------------------------------

    @classmethod
    def validate_summary(
        cls,
        summary: str | None,
    ) -> str:
        """
        Validate note summary.
        """

        if summary is None:
            return ""

        return cls.validate_description(
            summary,
            field_name="Summary",
            max_length=cls.DEFAULT_SUMMARY_MAX_LENGTH,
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
        Validate note slug.
        """

        if slug is None:
            return ""

        return super().validate_slug(
            slug,
            field_name="Slug",
        )

    # ---------------------------------------------------------
    # Visibility
    # ---------------------------------------------------------

    @classmethod
    def validate_visibility(
        cls,
        visibility: str,
        *,
        allowed_values: Iterable[str],
    ) -> str:
        """
        Validate note visibility.
        """

        visibility = visibility.strip().lower()

        allowed = {
            value.lower()
            for value in allowed_values
        }

        if visibility not in allowed:
            raise ValueError(
                f"Visibility must be one of: "
                f"{', '.join(sorted(allowed))}."
            )

        return visibility

    # ---------------------------------------------------------
    # Status
    # ---------------------------------------------------------

    @classmethod
    def validate_status(
        cls,
        status: str,
        *,
        allowed_values: Iterable[str],
    ) -> str:
        """
        Validate note status.
        """

        status = status.strip().lower()

        allowed = {
            value.lower()
            for value in allowed_values
        }

        if status not in allowed:
            raise ValueError(
                f"Status must be one of: "
                f"{', '.join(sorted(allowed))}."
            )

        return status

    # ---------------------------------------------------------
    # Color
    # ---------------------------------------------------------

    @classmethod
    def validate_color(
        cls,
        color: str | None,
    ) -> str:
        """
        Validate note color.
        """

        if color is None:
            return "#FFFFFF"

        return cls.validate_hex_color(color)
    
        # ---------------------------------------------------------
    # Categories
    # ---------------------------------------------------------

    @classmethod
    def validate_categories(
        cls,
        categories: Iterable[str] | None,
    ) -> list[str]:
        """
        Validate note categories.
        """

        if categories is None:
            return []

        return cls.validate_string_list(
            categories,
            field_name="Categories",
            min_items=1,
            max_items=20,
            item_min_length=1,
            item_max_length=100,
        )

    # ---------------------------------------------------------
    # Tags
    # ---------------------------------------------------------

    @classmethod
    def validate_tags(
        cls,
        tags: Iterable[str] | None,
    ) -> list[str]:
        """
        Validate note tags.
        """

        if tags is None:
            return []

        return cls.validate_string_list(
            tags,
            field_name="Tags",
            min_items=1,
            max_items=50,
            item_min_length=1,
            item_max_length=50,
        )

    # ---------------------------------------------------------
    # Reminder Date
    # ---------------------------------------------------------

    @classmethod
    def validate_reminder_at(
        cls,
        reminder_at: datetime | None,
    ) -> datetime | None:
        """
        Validate reminder datetime.
        """

        if reminder_at is None:
            return None

        return cls.validate_datetime(
            reminder_at,
            field_name="Reminder date",
        )

    # ---------------------------------------------------------
    # Published Date
    # ---------------------------------------------------------

    @classmethod
    def validate_published_at(
        cls,
        published_at: datetime | None,
    ) -> datetime | None:
        """
        Validate published datetime.
        """

        if published_at is None:
            return None

        return cls.validate_datetime(
            published_at,
            field_name="Published date",
        )

    # ---------------------------------------------------------
    # Archive Flag
    # ---------------------------------------------------------

    @classmethod
    def validate_archived(
        cls,
        archived: bool,
    ) -> bool:
        """
        Validate archive flag.
        """

        return cls.validate_boolean(
            archived,
            field_name="Archived",
        )

    # ---------------------------------------------------------
    # Favorite Flag
    # ---------------------------------------------------------

    @classmethod
    def validate_favorite(
        cls,
        favorite: bool,
    ) -> bool:
        """
        Validate favorite flag.
        """

        return cls.validate_boolean(
            favorite,
            field_name="Favorite",
        )

    # ---------------------------------------------------------
    # Pin Flag
    # ---------------------------------------------------------

    @classmethod
    def validate_pinned(
        cls,
        pinned: bool,
    ) -> bool:
        """
        Validate pinned flag.
        """

        return cls.validate_boolean(
            pinned,
            field_name="Pinned",
        )

    # ---------------------------------------------------------
    # Complete Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_note(
        cls,
        *,
        title: str,
        content: str,
        summary: str | None = None,
        slug: str | None = None,
        visibility: str,
        allowed_visibility: Iterable[str],
        status: str,
        allowed_statuses: Iterable[str],
        color: str | None = None,
        categories: Iterable[str] | None = None,
        tags: Iterable[str] | None = None,
        reminder_at: datetime | None = None,
        published_at: datetime | None = None,
        archived: bool = False,
        favorite: bool = False,
        pinned: bool = False,
    ) -> dict[str, object]:
        """
        Validate complete note payload.
        """

        return {
            "title": cls.validate_title(title),
            "content": cls.validate_content(content),
            "summary": cls.validate_summary(summary),
            "slug": cls.validate_slug(slug),
            "visibility": cls.validate_visibility(
                visibility,
                allowed_values=allowed_visibility,
            ),
            "status": cls.validate_status(
                status,
                allowed_values=allowed_statuses,
            ),
            "color": cls.validate_color(color),
            "categories": cls.validate_categories(
                categories,
            ),
            "tags": cls.validate_tags(
                tags,
            ),
            "reminder_at": cls.validate_reminder_at(
                reminder_at,
            ),
            "published_at": cls.validate_published_at(
                published_at,
            ),
            "archived": cls.validate_archived(
                archived,
            ),
            "favorite": cls.validate_favorite(
                favorite,
            ),
            "pinned": cls.validate_pinned(
                pinned,
            ),
        }

    # ---------------------------------------------------------
    # Utility
    # ---------------------------------------------------------

    @classmethod
    def is_valid(
        cls,
        *,
        title: str,
        content: str,
    ) -> bool:
        """
        Validate note without raising exceptions.
        """

        try:
            cls.validate_title(title)
            cls.validate_content(content)
            return True
        except ValueError:
            return False


__all__ = [
    "NoteValidator",
]