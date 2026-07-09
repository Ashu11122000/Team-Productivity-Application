"""
Notes domain constants.

This module centralizes reusable constants related to the Notes module
within the Team Productivity Platform.

These constants are shared across:

- SQLAlchemy models
- Pydantic schemas
- Services
- Repositories
- API routes
- Search
- AI integrations
"""

from __future__ import annotations

# =============================================================================
# Table Name
# =============================================================================

NOTES_TABLE = "notes"

BOOK_REFERENCES_TABLE = "book_references"

# =============================================================================
# Note Status
# =============================================================================

STATUS_DRAFT = "draft"

STATUS_ACTIVE = "active"

STATUS_ARCHIVED = "archived"

STATUS_DELETED = "deleted"

NOTE_STATUSES = (
    STATUS_DRAFT,
    STATUS_ACTIVE,
    STATUS_ARCHIVED,
    STATUS_DELETED,
)

# =============================================================================
# Visibility
# =============================================================================

PRIVATE = "private"

PUBLIC = "public"

SHARED = "shared"

NOTE_VISIBILITIES = (
    PRIVATE,
    PUBLIC,
    SHARED,
)

# =============================================================================
# Default Values
# =============================================================================

DEFAULT_STATUS = STATUS_ACTIVE

DEFAULT_VISIBILITY = PRIVATE

DEFAULT_COLOR = "#FFFFFF"

DEFAULT_ICON = "📝"

# =============================================================================
# Title Constraints
# =============================================================================

MIN_TITLE_LENGTH = 1

MAX_TITLE_LENGTH = 255

# =============================================================================
# Content Constraints
# =============================================================================

MIN_CONTENT_LENGTH = 1

MAX_CONTENT_LENGTH = 100000

# =============================================================================
# Summary Constraints
# =============================================================================

MAX_SUMMARY_LENGTH = 1000

# =============================================================================
# Search
# =============================================================================

MIN_SEARCH_LENGTH = 2

MAX_SEARCH_RESULTS = 100

DEFAULT_SEARCH_LIMIT = 20

# =============================================================================
# Sorting
# =============================================================================

SORT_CREATED_AT = "created_at"

SORT_UPDATED_AT = "updated_at"

SORT_TITLE = "title"

SORT_COLOR = "color"

DEFAULT_SORT_FIELD = SORT_UPDATED_AT

DEFAULT_SORT_ORDER = "desc"

# =============================================================================
# Rich Text Blocks (Future)
# =============================================================================

BLOCK_PARAGRAPH = "paragraph"

BLOCK_HEADING = "heading"

BLOCK_BULLET_LIST = "bullet_list"

BLOCK_NUMBERED_LIST = "numbered_list"

BLOCK_CHECKLIST = "checklist"

BLOCK_TABLE = "table"

BLOCK_CODE = "code"

BLOCK_QUOTE = "quote"

BLOCK_IMAGE = "image"

BLOCK_LINK = "link"

BLOCK_DIVIDER = "divider"

SUPPORTED_BLOCKS = (
    BLOCK_PARAGRAPH,
    BLOCK_HEADING,
    BLOCK_BULLET_LIST,
    BLOCK_NUMBERED_LIST,
    BLOCK_CHECKLIST,
    BLOCK_TABLE,
    BLOCK_CODE,
    BLOCK_QUOTE,
    BLOCK_IMAGE,
    BLOCK_LINK,
    BLOCK_DIVIDER,
)

# =============================================================================
# Markdown (Future)
# =============================================================================

MARKDOWN = "markdown"

PLAIN_TEXT = "plain_text"

HTML = "html"

SUPPORTED_CONTENT_FORMATS = (
    MARKDOWN,
    PLAIN_TEXT,
    HTML,
)

# =============================================================================
# Colors
# =============================================================================

WHITE = "#FFFFFF"

YELLOW = "#FFF9C4"

GREEN = "#C8E6C9"

BLUE = "#BBDEFB"

RED = "#FFCDD2"

PURPLE = "#E1BEE7"

ORANGE = "#FFE0B2"

PINK = "#F8BBD0"

GRAY = "#ECEFF1"

SUPPORTED_COLORS = (
    WHITE,
    YELLOW,
    GREEN,
    BLUE,
    RED,
    PURPLE,
    ORANGE,
    PINK,
    GRAY,
)

# =============================================================================
# Metadata Keys
# =============================================================================

NOTE_ID = "note_id"

USER_ID = "user_id"

TITLE = "title"

CONTENT = "content"

SUMMARY = "summary"

COLOR = "color"

ICON = "icon"

STATUS = "status"

VISIBILITY = "visibility"

IS_FAVORITE = "is_favorite"

IS_PINNED = "is_pinned"

IS_ARCHIVED = "is_archived"

CREATED_AT = "created_at"

UPDATED_AT = "updated_at"

ARCHIVED_AT = "archived_at"

# =============================================================================
# Book Reference
# =============================================================================

BOOK_TITLE = "book_title"

BOOK_AUTHOR = "book_author"

BOOK_ISBN = "book_isbn"

BOOK_KEY = "book_key"

BOOK_COVER = "book_cover"

BOOK_PUBLISHER = "book_publisher"

# =============================================================================
# AI Features (Future)
# =============================================================================

AI_SUMMARY = "summary"

AI_KEYWORDS = "keywords"

AI_TAGS = "tags"

AI_ACTION_ITEMS = "action_items"

AI_TRANSLATION = "translation"

# =============================================================================
# Export Formats (Future)
# =============================================================================

EXPORT_MARKDOWN = "md"

EXPORT_PDF = "pdf"

EXPORT_DOCX = "docx"

EXPORT_HTML = "html"

SUPPORTED_EXPORT_FORMATS = (
    EXPORT_MARKDOWN,
    EXPORT_PDF,
    EXPORT_DOCX,
    EXPORT_HTML,
)

# =============================================================================
# Note Actions
# =============================================================================

CREATE = "create"

UPDATE = "update"

DELETE = "delete"

ARCHIVE = "archive"

RESTORE = "restore"

SEARCH = "search"

EXPORT = "export"

IMPORT = "import"

CONVERT_TO_TASK = "convert_to_task"

# =============================================================================
# Pagination
# =============================================================================

DEFAULT_PAGE_SIZE = 20

MAX_PAGE_SIZE = 100