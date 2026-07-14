"""
Upload validation utilities.

This module contains validation helpers for uploaded files.

Responsibilities
----------------
- File name validation
- File extension validation
- MIME type validation
- File size validation
- Upload path validation
- Image dimension validation
- Collection validation

Validators remain framework-agnostic and raise only ValueError.
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable
from uuid import UUID

from app.validators.common import CommonValidator


class UploadValidator(CommonValidator):
    """
    Validator for uploaded files.
    """

    DEFAULT_FILENAME_MIN_LENGTH = 1
    DEFAULT_FILENAME_MAX_LENGTH = 255

    DEFAULT_MAX_FILES = 20

    DEFAULT_IMAGE_MIN_WIDTH = 1
    DEFAULT_IMAGE_MIN_HEIGHT = 1

    # ---------------------------------------------------------
    # File Name
    # ---------------------------------------------------------

    @classmethod
    def validate_filename(
        cls,
        value: str,
    ) -> str:
        """
        Validate uploaded filename.
        """

        value = cls.validate_length(
            cls.normalize_string(value),
            field_name="Filename",
            min_length=cls.DEFAULT_FILENAME_MIN_LENGTH,
            max_length=cls.DEFAULT_FILENAME_MAX_LENGTH,
        )

        invalid_characters = {
            "<",
            ">",
            ":",
            "\"",
            "/",
            "\\",
            "|",
            "?",
            "*",
        }

        if any(char in value for char in invalid_characters):
            raise ValueError(
                "Filename contains invalid characters."
            )

        return value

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
        Validate uploaded file extension.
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
        Validate uploaded MIME type.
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
        Validate uploaded file size.
        """

        return cls.validate_file_size(
            file_size,
            max_size=max_size,
        )

    # ---------------------------------------------------------
    # Upload Path
    # ---------------------------------------------------------

    @classmethod
    def validate_upload_path(
        cls,
        path: str | Path,
    ) -> Path:
        """
        Validate upload directory.
        """

        return cls.validate_path_exists(path)

    # ---------------------------------------------------------
    # Image Dimensions
    # ---------------------------------------------------------

    @classmethod
    def validate_image_width(
        cls,
        width: int,
    ) -> int:
        """
        Validate image width.
        """

        return cls.validate_integer(
            width,
            field_name="Image width",
            minimum=cls.DEFAULT_IMAGE_MIN_WIDTH,
        )

    @classmethod
    def validate_image_height(
        cls,
        height: int,
    ) -> int:
        """
        Validate image height.
        """

        return cls.validate_integer(
            height,
            field_name="Image height",
            minimum=cls.DEFAULT_IMAGE_MIN_HEIGHT,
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
    # UUID Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_upload_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate upload UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Upload ID",
        )

    @classmethod
    def validate_owner_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate upload owner UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Owner ID",
        )

    # ---------------------------------------------------------
    # Collections
    # ---------------------------------------------------------

    @classmethod
    def validate_upload_ids(
        cls,
        values: Iterable[UUID | str],
    ) -> list[UUID]:
        """
        Validate upload UUID collection.
        """

        return cls.validate_uuid_list(
            values,
            field_name="Upload IDs",
            min_items=1,
        )

    @classmethod
    def validate_filenames(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate filename collection.
        """

        filenames = [
            cls.validate_filename(filename)
            for filename in values
        ]

        cls.validate_collection(
            filenames,
            field_name="Filenames",
            min_items=1,
            max_items=cls.DEFAULT_MAX_FILES,
        )

        cls.ensure_unique(
            filenames,
            field_name="Filenames",
        )

        return filenames
    
        # ---------------------------------------------------------
    # Payload Helpers
    # ---------------------------------------------------------

    @classmethod
    def validate_upload_payload(
        cls,
        *,
        filename: str,
        mime_type: str,
        file_size: int,
        max_size: int,
        allowed_extensions: set[str],
        allowed_types: set[str],
        owner_id: UUID | str,
        upload_path: str | Path,
    ) -> dict[str, object]:
        """
        Validate upload payload.
        """

        return {
            "filename": cls.validate_filename(
                filename,
            ),
            "extension": cls.validate_extension(
                filename,
                allowed_extensions=allowed_extensions,
            ),
            "mime_type": cls.validate_content_type(
                mime_type,
                allowed_types=allowed_types,
            ),
            "file_size": cls.validate_size(
                file_size,
                max_size=max_size,
            ),
            "owner_id": cls.validate_owner_id(
                owner_id,
            ),
            "upload_path": cls.validate_upload_path(
                upload_path,
            ),
        }

    @classmethod
    def validate_image_upload_payload(
        cls,
        *,
        filename: str,
        mime_type: str,
        file_size: int,
        max_size: int,
        allowed_extensions: set[str],
        allowed_types: set[str],
        owner_id: UUID | str,
        upload_path: str | Path,
        width: int,
        height: int,
    ) -> dict[str, object]:
        """
        Validate image upload payload.
        """

        payload = cls.validate_upload_payload(
            filename=filename,
            mime_type=mime_type,
            file_size=file_size,
            max_size=max_size,
            allowed_extensions=allowed_extensions,
            allowed_types=allowed_types,
            owner_id=owner_id,
            upload_path=upload_path,
        )

        payload["width"] = cls.validate_image_width(
            width,
        )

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
        Normalize uploaded filename.
        """

        return cls.normalize_string(value)

    @classmethod
    def normalize_filenames(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Normalize filename collection.
        """

        return [
            cls.normalize_string(filename)
            for filename in values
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
        Validate upload identifier.
        """

        return super().validate_identifier(
            value,
            field_name="Upload identifier",
            min_length=2,
            max_length=100,
        )

    @classmethod
    def validate_paths(
        cls,
        values: Iterable[str | Path],
    ) -> list[Path]:
        """
        Validate collection of upload paths.
        """

        paths = [
            cls.validate_upload_path(path)
            for path in values
        ]

        cls.validate_collection(
            paths,
            field_name="Upload paths",
            min_items=1,
            max_items=cls.DEFAULT_MAX_FILES,
        )

        cls.ensure_unique(
            paths,
            field_name="Upload paths",
        )

        return paths

    @classmethod
    def validate_extensions(
        cls,
        values: Iterable[str],
        *,
        allowed_extensions: set[str],
    ) -> list[str]:
        """
        Validate collection of file extensions.
        """

        extensions = []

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
            field_name="Extensions",
            min_items=1,
            max_items=len(allowed_extensions),
        )

        cls.ensure_unique(
            extensions,
            field_name="Extensions",
        )

        return extensions


__all__ = [
    "UploadValidator",
]

