"""
Comment validation utilities.

This module contains validation helpers for comment-related operations.

Responsibilities
----------------
- Comment content validation
- UUID validation
- Parent comment validation
- Mention validation
- Attachment validation
- Search validation
- Collection validation

Validators remain framework-agnostic and raise only ValueError.
"""

from __future__ import annotations

from typing import Iterable
from uuid import UUID

from app.validators.common import CommonValidator


class CommentValidator(CommonValidator):
    """
    Validator for comment-related data.
    """

    DEFAULT_CONTENT_MIN_LENGTH = 1
    DEFAULT_CONTENT_MAX_LENGTH = 10000

    DEFAULT_MAX_ATTACHMENTS = 50
    DEFAULT_MAX_MENTIONS = 100
    DEFAULT_MAX_KEYWORDS = 50

    # ---------------------------------------------------------
    # Content
    # ---------------------------------------------------------

    @classmethod
    def validate_content(
        cls,
        value: str,
    ) -> str:
        """
        Validate comment content.
        """

        return cls.validate_length(
            cls.normalize_string(value),
            field_name="Comment content",
            min_length=cls.DEFAULT_CONTENT_MIN_LENGTH,
            max_length=cls.DEFAULT_CONTENT_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # UUID Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_comment_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate comment UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Comment ID",
        )

    @classmethod
    def validate_parent_comment_id(
        cls,
        value: UUID | str | None,
    ) -> UUID | None:
        """
        Validate optional parent comment UUID.
        """

        if value is None:
            return None

        return cls.validate_uuid(
            value,
            field_name="Parent comment ID",
        )

    @classmethod
    def validate_author_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate author UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Author ID",
        )

    @classmethod
    def validate_note_id(
        cls,
        value: UUID | str | None,
    ) -> UUID | None:
        """
        Validate note UUID.
        """

        if value is None:
            return None

        return cls.validate_uuid(
            value,
            field_name="Note ID",
        )

    @classmethod
    def validate_project_id(
        cls,
        value: UUID | str | None,
    ) -> UUID | None:
        """
        Validate project UUID.
        """

        if value is None:
            return None

        return cls.validate_uuid(
            value,
            field_name="Project ID",
        )

    @classmethod
    def validate_task_id(
        cls,
        value: UUID | str | None,
    ) -> UUID | None:
        """
        Validate task UUID.
        """

        if value is None:
            return None

        return cls.validate_uuid(
            value,
            field_name="Task ID",
        )

    # ---------------------------------------------------------
    # Collections
    # ---------------------------------------------------------

    @classmethod
    def validate_comment_ids(
        cls,
        values: Iterable[UUID | str],
    ) -> list[UUID]:
        """
        Validate collection of comment UUIDs.
        """

        return cls.validate_uuid_list(
            values,
            field_name="Comment IDs",
            min_items=1,
        )

    @classmethod
    def validate_attachment_ids(
        cls,
        values: Iterable[UUID | str],
    ) -> list[UUID]:
        """
        Validate attachment UUID collection.
        """

        attachments = cls.validate_uuid_list(
            values,
            field_name="Attachment IDs",
            min_items=1,
        )

        cls.validate_collection(
            attachments,
            field_name="Attachment IDs",
            min_items=1,
            max_items=cls.DEFAULT_MAX_ATTACHMENTS,
        )

        return attachments

    @classmethod
    def validate_mentions(
        cls,
        values: Iterable[UUID | str],
    ) -> list[UUID]:
        """
        Validate mentioned user UUID collection.
        """

        mentions = cls.validate_uuid_list(
            values,
            field_name="Mentions",
            min_items=1,
        )

        cls.validate_collection(
            mentions,
            field_name="Mentions",
            min_items=1,
            max_items=cls.DEFAULT_MAX_MENTIONS,
        )

        return mentions

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    @classmethod
    def validate_search_query(
        cls,
        value: str,
    ) -> str:
        """
        Validate comment search query.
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
        Validate comment keywords.
        """

        return super().validate_keywords(
            values,
            min_items=1,
            max_items=cls.DEFAULT_MAX_KEYWORDS,
            max_length=50,
        )
        
            # ---------------------------------------------------------
    # Payload Helpers
    # ---------------------------------------------------------

    @classmethod
    def validate_create_payload(
        cls,
        *,
        content: str,
        author_id: UUID | str,
        parent_comment_id: UUID | str | None = None,
        note_id: UUID | str | None = None,
        project_id: UUID | str | None = None,
        task_id: UUID | str | None = None,
        attachment_ids: Iterable[UUID | str] | None = None,
        mentions: Iterable[UUID | str] | None = None,
    ) -> dict[str, object]:
        """
        Validate comment creation payload.
        """

        payload: dict[str, object] = {
            "content": cls.validate_content(content),
            "author_id": cls.validate_author_id(
                author_id,
            ),
            "parent_comment_id": (
                cls.validate_parent_comment_id(
                    parent_comment_id,
                )
            ),
            "note_id": cls.validate_note_id(
                note_id,
            ),
            "project_id": cls.validate_project_id(
                project_id,
            ),
            "task_id": cls.validate_task_id(
                task_id,
            ),
        }

        if attachment_ids is not None:
            payload["attachment_ids"] = (
                cls.validate_attachment_ids(
                    attachment_ids,
                )
            )

        if mentions is not None:
            payload["mentions"] = (
                cls.validate_mentions(
                    mentions,
                )
            )

        return payload

    @classmethod
    def validate_update_payload(
        cls,
        *,
        content: str | None = None,
        parent_comment_id: UUID | str | None = None,
        attachment_ids: Iterable[UUID | str] | None = None,
        mentions: Iterable[UUID | str] | None = None,
    ) -> dict[str, object]:
        """
        Validate partial comment update payload.
        """

        payload: dict[str, object] = {}

        if content is not None:
            payload["content"] = cls.validate_content(
                content,
            )

        if parent_comment_id is not None:
            payload["parent_comment_id"] = (
                cls.validate_parent_comment_id(
                    parent_comment_id,
                )
            )

        if attachment_ids is not None:
            payload["attachment_ids"] = (
                cls.validate_attachment_ids(
                    attachment_ids,
                )
            )

        if mentions is not None:
            payload["mentions"] = (
                cls.validate_mentions(
                    mentions,
                )
            )

        return payload

    # ---------------------------------------------------------
    # Normalization Helpers
    # ---------------------------------------------------------

    @classmethod
    def normalize_content(
        cls,
        value: str,
    ) -> str:
        """
        Normalize comment content.
        """

        return cls.normalize_string(value)

    @classmethod
    def normalize_keywords(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Normalize comment keywords.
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
        Validate comment identifier.
        """

        return super().validate_identifier(
            value,
            field_name="Comment identifier",
            min_length=2,
            max_length=100,
        )

    @classmethod
    def validate_contents(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate collection of comment contents.
        """

        contents = [
            cls.validate_content(content)
            for content in values
        ]

        cls.validate_collection(
            contents,
            field_name="Comment contents",
            min_items=1,
            max_items=100,
        )

        cls.ensure_unique(
            contents,
            field_name="Comment contents",
        )

        return contents


__all__ = [
    "CommentValidator",
]