"""
Attachment validation utilities.

This module contains validation helpers for attachment-related operations.

Responsibilities
----------------
- Attachment filename validation
- File extension validation
- MIME type validation
- File size validation
- URL validation
- UUID validation
- Image dimension validation
- Collection validation
- Search validation

Validators remain framework-agnostic and raise only ValueError.
"""

from __future__ import annotations

from typing import Iterable
from uuid import UUID

from app.validators.common import CommonValidator


class AttachmentValidator(CommonValidator):
    """
    Validator for attachment-related data.
    """

    DEFAULT_FILENAME_MIN_LENGTH = 1
    DEFAULT_FILENAME_MAX_LENGTH = 255

    DEFAULT_URL_MAX_LENGTH = 2048

    DEFAULT_MAX_ATTACHMENTS = 100

    DEFAULT_MAX_KEYWORDS = 50

    # ---------------------------------------------------------
    # Filename
    # ---------------------------------------------------------

    @classmethod
    def validate_filename(
        cls,
        value: str,
    ) -> str:
        """
        Validate attachment filename.
        """

        return cls.validate_length(
            cls.normalize_string(value),
            field_name="Attachment filename",
            min_length=cls.DEFAULT_FILENAME_MIN_LENGTH,
            max_length=cls.DEFAULT_FILENAME_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Extension
    # ---------------------------------------------------------

    @classmethod
    def validate_extension(
        cls,
        filename: str,
        *,
        allowed_extensions: set[str],
    ) -> str:
        """
        Validate attachment file extension.
        """

        cls.validate_filename(filename)

        return cls.validate_file_extension(
            filename,
            allowed_extensions=allowed_extensions,
        )

    # ---------------------------------------------------------
    # MIME Type
    # ---------------------------------------------------------

    @classmethod
    def validate_content_type(
        cls,
        mime_type: str,
        *,
        allowed_types: set[str],
    ) -> str:
        """
        Validate attachment MIME type.
        """

        return cls.validate_mime_type(
            mime_type,
            allowed_types=allowed_types,
        )

    # ---------------------------------------------------------
    # File Size
    # ---------------------------------------------------------

    @classmethod
    def validate_size(
        cls,
        file_size: int,
        *,
        max_size: int,
    ) -> int:
        """
        Validate attachment size.
        """

        return cls.validate_file_size(
            file_size,
            max_size=max_size,
        )

    # ---------------------------------------------------------
    # URL
    # ---------------------------------------------------------

    @classmethod
    def validate_url(
        cls,
        value: str,
    ) -> str:
        """
        Validate attachment URL.
        """

        value = cls.validate_length(
            cls.normalize_string(value),
            field_name="Attachment URL",
            min_length=1,
            max_length=cls.DEFAULT_URL_MAX_LENGTH,
        )

        return super().validate_url(
            value,
            field_name="Attachment URL",
        )

    # ---------------------------------------------------------
    # UUID Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_attachment_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate attachment UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Attachment ID",
        )

    @classmethod
    def validate_owner_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate owner UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Owner ID",
        )

    @classmethod
    def validate_uploader_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate uploader UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Uploader ID",
        )

    # ---------------------------------------------------------
    # Image Dimensions
    # ---------------------------------------------------------

    @classmethod
    def validate_image_width(
        cls,
        value: int,
    ) -> int:
        """
        Validate image width.
        """

        return cls.validate_positive_integer(
            value,
            field_name="Image width",
        )

    @classmethod
    def validate_image_height(
        cls,
        value: int,
    ) -> int:
        """
        Validate image height.
        """

        return cls.validate_positive_integer(
            value,
            field_name="Image height",
        )

    @classmethod
    def validate_image_dimensions(
        cls,
        *,
        width: int,
        height: int,
    ) -> tuple[int, int]:
        """
        Validate image dimensions.
        """

        return (
            cls.validate_image_width(width),
            cls.validate_image_height(height),
        )

    # ---------------------------------------------------------
    # Collections
    # ---------------------------------------------------------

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
    def validate_filenames(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate attachment filename collection.
        """

        filenames = [
            cls.validate_filename(filename)
            for filename in values
        ]

        cls.validate_collection(
            filenames,
            field_name="Attachment filenames",
            min_items=1,
            max_items=cls.DEFAULT_MAX_ATTACHMENTS,
        )

        cls.ensure_unique(
            filenames,
            field_name="Attachment filenames",
        )

        return filenames

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    @classmethod
    def validate_search_query(
        cls,
        value: str,
    ) -> str:
        """
        Validate attachment search query.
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
        Validate attachment keywords.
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
        filename: str,
        content_type: str,
        file_size: int,
        max_size: int,
        allowed_extensions: set[str],
        allowed_types: set[str],
        owner_id: UUID | str,
        uploader_id: UUID | str,
        url: str,
        width: int | None = None,
        height: int | None = None,
    ) -> dict[str, object]:
        """
        Validate attachment creation payload.
        """

        payload: dict[str, object] = {
            "filename": cls.validate_filename(
                filename,
            ),
            "extension": cls.validate_extension(
                filename,
                allowed_extensions=allowed_extensions,
            ),
            "content_type": cls.validate_content_type(
                content_type,
                allowed_types=allowed_types,
            ),
            "file_size": cls.validate_size(
                file_size,
                max_size=max_size,
            ),
            "owner_id": cls.validate_owner_id(
                owner_id,
            ),
            "uploader_id": cls.validate_uploader_id(
                uploader_id,
            ),
            "url": cls.validate_url(
                url,
            ),
        }

        if width is not None:
            payload["width"] = cls.validate_image_width(
                width,
            )

        if height is not None:
            payload["height"] = cls.validate_image_height(
                height,
            )

        return payload

    @classmethod
    def validate_update_payload(
        cls,
        *,
        filename: str | None = None,
        content_type: str | None = None,
        file_size: int | None = None,
        max_size: int | None = None,
        allowed_extensions: set[str] | None = None,
        allowed_types: set[str] | None = None,
        url: str | None = None,
        width: int | None = None,
        height: int | None = None,
    ) -> dict[str, object]:
        """
        Validate partial attachment update payload.
        """

        payload: dict[str, object] = {}

        if filename is not None:
            payload["filename"] = cls.validate_filename(
                filename,
            )

            if allowed_extensions is not None:
                payload["extension"] = (
                    cls.validate_extension(
                        filename,
                        allowed_extensions=allowed_extensions,
                    )
                )

        if (
            content_type is not None
            and allowed_types is not None
        ):
            payload["content_type"] = (
                cls.validate_content_type(
                    content_type,
                    allowed_types=allowed_types,
                )
            )

        if (
            file_size is not None
            and max_size is not None
        ):
            payload["file_size"] = cls.validate_size(
                file_size,
                max_size=max_size,
            )

        if url is not None:
            payload["url"] = cls.validate_url(
                url,
            )

        if width is not None:
            payload["width"] = cls.validate_image_width(
                width,
            )

        if height is not None:
            payload["height"] = cls.validate_image_height(
                height,
            )

        return payload

    # ---------------------------------------------------------
    # Normalization Helpers
    # ---------------------------------------------------------

    @classmethod
    def normalize_filename(
        cls,
        value: str,
    ) -> str:
        """
        Normalize attachment filename.
        """

        return cls.normalize_string(value)

    @classmethod
    def normalize_url(
        cls,
        value: str,
    ) -> str:
        """
        Normalize attachment URL.
        """

        return cls.normalize_string(value)

    @classmethod
    def normalize_keywords(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Normalize attachment keywords.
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
        Validate attachment identifier.
        """

        return super().validate_identifier(
            value,
            field_name="Attachment identifier",
            min_length=2,
            max_length=100,
        )

    @classmethod
    def validate_urls(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate collection of attachment URLs.
        """

        urls = [
            cls.validate_url(url)
            for url in values
        ]

        cls.validate_collection(
            urls,
            field_name="Attachment URLs",
            min_items=1,
            max_items=cls.DEFAULT_MAX_ATTACHMENTS,
        )

        cls.ensure_unique(
            urls,
            field_name="Attachment URLs",
        )

        return urls

    @classmethod
    def validate_extensions(
        cls,
        values: Iterable[str],
        *,
        allowed_extensions: set[str],
    ) -> list[str]:
        """
        Validate collection of attachment extensions.
        """

        extensions: list[str] = []

        for extension in values:
            normalized = extension.strip().lower()

            if not normalized.startswith("."):
                normalized = f".{normalized}"

            if normalized not in allowed_extensions:
                allowed = ", ".join(
                    sorted(allowed_extensions)
                )

                raise ValueError(
                    f"Unsupported file extension "
                    f"'{normalized}'. "
                    f"Allowed: {allowed}"
                )

            extensions.append(normalized)

        cls.validate_collection(
            extensions,
            field_name="Attachment extensions",
            min_items=1,
            max_items=len(allowed_extensions),
        )

        cls.ensure_unique(
            extensions,
            field_name="Attachment extensions",
        )

        return extensions


__all__ = [
    "AttachmentValidator",
]