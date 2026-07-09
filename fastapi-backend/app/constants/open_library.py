"""
Open Library integration constants.

This module centralizes reusable constants for the Open Library API.

Environment-specific configuration such as OPEN_LIBRARY_BASE_URL
is loaded from app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# API Endpoints
# =============================================================================

SEARCH_ENDPOINT = "/search.json"

WORKS_ENDPOINT = "/works"

EDITIONS_ENDPOINT = "/books"

AUTHORS_ENDPOINT = "/authors"

COVERS_ENDPOINT = "/b"

# =============================================================================
# Search Parameters
# =============================================================================

QUERY = "q"

TITLE = "title"

AUTHOR = "author"

ISBN = "isbn"

SUBJECT = "subject"

PUBLISHER = "publisher"

LANGUAGE = "language"

LIMIT = "limit"

OFFSET = "offset"

PAGE = "page"

FIELDS = "fields"

SORT = "sort"

# =============================================================================
# Search Fields
# =============================================================================

KEY = "key"

TYPE = "type"

TITLE_FIELD = "title"

SUBTITLE = "subtitle"

AUTHOR_NAME = "author_name"

AUTHOR_KEY = "author_key"

FIRST_PUBLISH_YEAR = "first_publish_year"

PUBLISH_YEAR = "publish_year"

PUBLISH_DATE = "publish_date"

NUMBER_OF_PAGES_MEDIAN = "number_of_pages_median"

ISBN_FIELD = "isbn"

COVER_I = "cover_i"

EDITION_COUNT = "edition_count"

LANGUAGE_FIELD = "language"

PUBLISHER_FIELD = "publisher"

SUBJECT_FIELD = "subject"

SEED = "seed"

# =============================================================================
# Work Fields
# =============================================================================

DESCRIPTION = "description"

SUBJECTS = "subjects"

EXCERPTS = "excerpts"

LINKS = "links"

CREATED = "created"

LAST_MODIFIED = "last_modified"

REVISION = "revision"

LATEST_REVISION = "latest_revision"

# =============================================================================
# Author Fields
# =============================================================================

NAME = "name"

BIRTH_DATE = "birth_date"

DEATH_DATE = "death_date"

BIO = "bio"

PERSONAL_NAME = "personal_name"

ALTERNATE_NAMES = "alternate_names"

# =============================================================================
# Cover Sizes
# =============================================================================

SMALL = "S"

MEDIUM = "M"

LARGE = "L"

SUPPORTED_COVER_SIZES = (
    SMALL,
    MEDIUM,
    LARGE,
)

# =============================================================================
# Cover Types
# =============================================================================

ISBN_COVER = "isbn"

OLID_COVER = "olid"

ID_COVER = "id"

# =============================================================================
# Default Values
# =============================================================================

DEFAULT_LIMIT = 20

MAX_LIMIT = 100

DEFAULT_PAGE = 1

DEFAULT_COVER_SIZE = MEDIUM

# =============================================================================
# Sort Options
# =============================================================================

SORT_RELEVANCE = "relevance"

SORT_NEW = "new"

SORT_OLD = "old"

SUPPORTED_SORT_OPTIONS = (
    SORT_RELEVANCE,
    SORT_NEW,
    SORT_OLD,
)

# =============================================================================
# Search Types
# =============================================================================

SEARCH_BY_TITLE = "title"

SEARCH_BY_AUTHOR = "author"

SEARCH_BY_ISBN = "isbn"

SEARCH_BY_SUBJECT = "subject"

SEARCH_BY_PUBLISHER = "publisher"

# =============================================================================
# Languages
# =============================================================================

ENGLISH = "eng"

HINDI = "hin"

FRENCH = "fre"

GERMAN = "ger"

SPANISH = "spa"

# =============================================================================
# Response Metadata
# =============================================================================

NUM_FOUND = "numFound"

START = "start"

DOCS = "docs"

NUM_FOUND_EXACT = "numFoundExact"

# =============================================================================
# Book Metadata Keys
# =============================================================================

BOOK_ID = "book_id"

BOOK_KEY = "book_key"

BOOK_TITLE = "book_title"

BOOK_SUBTITLE = "book_subtitle"

BOOK_AUTHOR = "book_author"

BOOK_ISBN = "book_isbn"

BOOK_PUBLISHER = "book_publisher"

BOOK_LANGUAGE = "book_language"

BOOK_PUBLISH_YEAR = "book_publish_year"

BOOK_DESCRIPTION = "book_description"

BOOK_COVER_URL = "book_cover_url"

# =============================================================================
# Cache Keys
# =============================================================================

SEARCH_CACHE_PREFIX = "book_search"

BOOK_CACHE_PREFIX = "book"

AUTHOR_CACHE_PREFIX = "author"

# =============================================================================
# Import Sources
# =============================================================================

OPEN_LIBRARY = "open_library"

ISBNDB = "isbndb"

GOOGLE_BOOKS = "google_books"

# =============================================================================
# Future AI Integration
# =============================================================================

SUMMARY = "summary"

KEYWORDS = "keywords"

TAGS = "tags"

# =============================================================================
# Common Actions
# =============================================================================

SEARCH = "search"

GET_BOOK = "get_book"

GET_AUTHOR = "get_author"

GET_COVER = "get_cover"