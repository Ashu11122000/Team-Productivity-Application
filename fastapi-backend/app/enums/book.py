"""
Book-related enumerations.

These enums provide a centralized source of truth for the Book References
and Knowledge Management modules.

Used by:

- SQLAlchemy Models
- Pydantic Schemas
- Book Service
- Open Library Integration
- Search Service
- Analytics
- API Routers
"""

from enum import StrEnum


class BookProvider(StrEnum):
    """External provider supplying book metadata."""

    OPEN_LIBRARY = "open_library"
    GOOGLE_BOOKS = "google_books"
    MANUAL = "manual"


class BookReferenceType(StrEnum):
    """How a book is referenced within the platform."""

    REFERENCE = "reference"
    RECOMMENDATION = "recommendation"
    CITATION = "citation"
    RESOURCE = "resource"


class BookStatus(StrEnum):
    """Lifecycle status of a book reference."""

    ACTIVE = "active"
    ARCHIVED = "archived"
    DELETED = "deleted"


class BookFormat(StrEnum):
    """Book format."""

    HARDCOVER = "hardcover"
    PAPERBACK = "paperback"
    EBOOK = "ebook"
    AUDIOBOOK = "audiobook"
    UNKNOWN = "unknown"


class BookLanguage(StrEnum):
    """
    Supported language codes.

    Uses ISO 639-1 language codes where applicable.
    """

    ENGLISH = "en"
    HINDI = "hi"
    FRENCH = "fr"
    GERMAN = "de"
    SPANISH = "es"
    JAPANESE = "ja"
    CHINESE = "zh"
    OTHER = "other"


class ReadingStatus(StrEnum):
    """User reading progress."""

    NOT_STARTED = "not_started"
    READING = "reading"
    COMPLETED = "completed"
    ON_HOLD = "on_hold"
    DROPPED = "dropped"


class BookSortField(StrEnum):
    """Supported sorting fields for book search."""

    TITLE = "title"
    AUTHOR = "author"
    PUBLISHED_YEAR = "published_year"
    RATING = "rating"
    CREATED_AT = "created_at"


class BookSearchScope(StrEnum):
    """Search source for book discovery."""

    LOCAL = "local"
    EXTERNAL = "external"
    ALL = "all"