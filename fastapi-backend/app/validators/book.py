"""
Book validation utilities.

Reusable validators for books and external book metadata.

Responsibilities
----------------
- Book title validation
- Subtitle validation
- Author validation
- ISBN-10 validation
- ISBN-13 validation
- Open Library ID validation
- Publisher validation
- Publication year validation
"""

from __future__ import annotations

import re
from datetime import datetime
from typing import Iterable

from app.validators.common import CommonValidator


class BookValidator(CommonValidator):
    """
    Collection of reusable book validation helpers.
    """

    DEFAULT_TITLE_MAX_LENGTH = 300
    DEFAULT_SUBTITLE_MAX_LENGTH = 300
    DEFAULT_AUTHOR_MAX_LENGTH = 200
    DEFAULT_PUBLISHER_MAX_LENGTH = 200

    ISBN10_PATTERN = r"^\d{9}[\dXx]$"
    ISBN13_PATTERN = r"^\d{13}$"

    OPEN_LIBRARY_ID_PATTERN = (
        r"^OL\d+[AMW]$"
    )

    # ---------------------------------------------------------
    # Title
    # ---------------------------------------------------------

    @classmethod
    def validate_title(
        cls,
        title: str,
    ) -> str:
        """
        Validate book title.
        """

        return super().validate_title(
            title,
            field_name="Book title",
            min_length=1,
            max_length=cls.DEFAULT_TITLE_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Subtitle
    # ---------------------------------------------------------

    @classmethod
    def validate_subtitle(
        cls,
        subtitle: str | None,
    ) -> str:
        """
        Validate subtitle.
        """

        if subtitle is None:
            return ""

        return cls.validate_description(
            subtitle,
            field_name="Subtitle",
            max_length=cls.DEFAULT_SUBTITLE_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Author
    # ---------------------------------------------------------

    @classmethod
    def validate_author(
        cls,
        author: str,
    ) -> str:
        """
        Validate author name.
        """

        return cls.validate_name(
            author,
            field_name="Author",
            min_length=2,
            max_length=cls.DEFAULT_AUTHOR_MAX_LENGTH,
        )

    @classmethod
    def validate_authors(
        cls,
        authors: Iterable[str],
    ) -> list[str]:
        """
        Validate author list.
        """

        items = [
            cls.validate_author(author)
            for author in authors
        ]

        cls.validate_collection(
            items,
            field_name="Authors",
            min_items=1,
            max_items=20,
        )

        cls.ensure_unique(
            items,
            field_name="Authors",
        )

        return items

    # ---------------------------------------------------------
    # ISBN-10
    # ---------------------------------------------------------

    @classmethod
    def validate_isbn10(
        cls,
        isbn: str | None,
    ) -> str:
        """
        Validate ISBN-10 format.
        """

        if isbn is None:
            return ""

        isbn = isbn.replace("-", "").strip()

        if re.fullmatch(
            cls.ISBN10_PATTERN,
            isbn,
        ) is None:
            raise ValueError(
                "Invalid ISBN-10."
            )

        return isbn.upper()

    # ---------------------------------------------------------
    # ISBN-13
    # ---------------------------------------------------------

    @classmethod
    def validate_isbn13(
        cls,
        isbn: str | None,
    ) -> str:
        """
        Validate ISBN-13 format.
        """

        if isbn is None:
            return ""

        isbn = isbn.replace("-", "").strip()

        if re.fullmatch(
            cls.ISBN13_PATTERN,
            isbn,
        ) is None:
            raise ValueError(
                "Invalid ISBN-13."
            )

        return isbn

    # ---------------------------------------------------------
    # Open Library ID
    # ---------------------------------------------------------

    @classmethod
    def validate_open_library_id(
        cls,
        value: str | None,
    ) -> str:
        """
        Validate Open Library identifier.

        Examples

        OL12345M
        OL12345A
        OL12345W
        """

        if value is None:
            return ""

        value = value.strip().upper()

        if re.fullmatch(
            cls.OPEN_LIBRARY_ID_PATTERN,
            value,
        ) is None:
            raise ValueError(
                "Invalid Open Library ID."
            )

        return value

    # ---------------------------------------------------------
    # Publisher
    # ---------------------------------------------------------

    @classmethod
    def validate_publisher(
        cls,
        publisher: str | None,
    ) -> str:
        """
        Validate publisher.
        """

        if publisher is None:
            return ""

        return cls.validate_name(
            publisher,
            field_name="Publisher",
            min_length=2,
            max_length=cls.DEFAULT_PUBLISHER_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Publication Year
    # ---------------------------------------------------------

    @classmethod
    def validate_publication_year(
        cls,
        year: int | None,
    ) -> int | None:
        """
        Validate publication year.
        """

        if year is None:
            return None

        current_year = datetime.now().year

        return cls.validate_integer(
            year,
            field_name="Publication year",
            minimum=1400,
            maximum=current_year + 5,
        )
        
            # ---------------------------------------------------------
    # Edition
    # ---------------------------------------------------------

    @classmethod
    def validate_edition(
        cls,
        edition: str | None,
    ) -> str:
        """
        Validate book edition.
        """

        if edition is None:
            return ""

        return cls.validate_length(
            edition,
            field_name="Edition",
            min_length=1,
            max_length=100,
        )

    # ---------------------------------------------------------
    # Language
    # ---------------------------------------------------------

    @classmethod
    def validate_language(
        cls,
        language: str | None,
    ) -> str:
        """
        Validate language code.

        Examples:
            en
            en-US
            hi
            fr
        """

        if language is None:
            return ""

        return cls.validate_language_code(language)

    # ---------------------------------------------------------
    # Page Count
    # ---------------------------------------------------------

    @classmethod
    def validate_page_count(
        cls,
        page_count: int | None,
    ) -> int | None:
        """
        Validate number of pages.
        """

        if page_count is None:
            return None

        return cls.validate_integer(
            page_count,
            field_name="Page count",
            minimum=1,
            maximum=100_000,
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
        Validate book description.
        """

        if description is None:
            return ""

        return super().validate_description(
            description,
            field_name="Description",
            max_length=10_000,
        )

    # ---------------------------------------------------------
    # Cover URL
    # ---------------------------------------------------------

    @classmethod
    def validate_cover_url(
        cls,
        cover_url: str | None,
    ) -> str:
        """
        Validate cover image URL.
        """

        if cover_url is None:
            return ""

        return cls.validate_url(
            cover_url,
            field_name="Cover URL",
        )

    # ---------------------------------------------------------
    # Categories
    # ---------------------------------------------------------

    @classmethod
    def validate_categories(
        cls,
        categories: Iterable[str] | None,
    ) -> list[str]:
        """
        Validate book categories.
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
        Validate book tags.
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
    # Complete Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_book(
        cls,
        *,
        title: str,
        subtitle: str | None = None,
        authors: Iterable[str],
        isbn10: str | None = None,
        isbn13: str | None = None,
        open_library_id: str | None = None,
        publisher: str | None = None,
        publication_year: int | None = None,
        edition: str | None = None,
        language: str | None = None,
        page_count: int | None = None,
        description: str | None = None,
        cover_url: str | None = None,
        categories: Iterable[str] | None = None,
        tags: Iterable[str] | None = None,
    ) -> dict[str, object]:
        """
        Validate complete book payload.
        """

        return {
            "title": cls.validate_title(title),
            "subtitle": cls.validate_subtitle(subtitle),
            "authors": cls.validate_authors(authors),
            "isbn10": cls.validate_isbn10(isbn10),
            "isbn13": cls.validate_isbn13(isbn13),
            "open_library_id": cls.validate_open_library_id(
                open_library_id
            ),
            "publisher": cls.validate_publisher(
                publisher
            ),
            "publication_year": cls.validate_publication_year(
                publication_year
            ),
            "edition": cls.validate_edition(
                edition
            ),
            "language": cls.validate_language(
                language
            ),
            "page_count": cls.validate_page_count(
                page_count
            ),
            "description": cls.validate_description(
                description
            ),
            "cover_url": cls.validate_cover_url(
                cover_url
            ),
            "categories": cls.validate_categories(
                categories
            ),
            "tags": cls.validate_tags(
                tags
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
        authors: Iterable[str],
    ) -> bool:
        """
        Validate book without raising exceptions.
        """

        try:
            cls.validate_title(title)
            cls.validate_authors(authors)
            return True
        except ValueError:
            return False


__all__ = [
    "BookValidator",
]