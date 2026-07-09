"""
Pagination-related constants.

This module centralizes reusable pagination constants used throughout
the Team Productivity Platform.

Environment-specific pagination configuration such as
DEFAULT_PAGE_SIZE and MAX_PAGE_SIZE is loaded from
app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Query Parameters
# =============================================================================

PAGE = "page"

PAGE_SIZE = "page_size"

LIMIT = "limit"

OFFSET = "offset"

CURSOR = "cursor"

# =============================================================================
# Response Keys
# =============================================================================

ITEMS = "items"

TOTAL_ITEMS = "total_items"

TOTAL_PAGES = "total_pages"

CURRENT_PAGE = "current_page"

NEXT_PAGE = "next_page"

PREVIOUS_PAGE = "previous_page"

HAS_NEXT = "has_next"

HAS_PREVIOUS = "has_previous"

PAGE_SIZE_KEY = "page_size"

OFFSET_KEY = "offset"

LIMIT_KEY = "limit"

COUNT = "count"

META = "meta"

PAGINATION = "pagination"

# =============================================================================
# Sorting Parameters
# =============================================================================

SORT_BY = "sort_by"

SORT_ORDER = "sort_order"

ORDER_BY = "order_by"

# =============================================================================
# Sort Directions
# =============================================================================

ASCENDING = "asc"

DESCENDING = "desc"

SORT_DIRECTIONS = (
    ASCENDING,
    DESCENDING,
)

# =============================================================================
# Default Sorting
# =============================================================================

DEFAULT_SORT_FIELD = "created_at"

DEFAULT_SORT_DIRECTION = DESCENDING

# =============================================================================
# Cursor Pagination
# =============================================================================

AFTER = "after"

BEFORE = "before"

NEXT_CURSOR = "next_cursor"

PREVIOUS_CURSOR = "previous_cursor"

# =============================================================================
# Offset Pagination
# =============================================================================

DEFAULT_OFFSET = 0

FIRST_PAGE = 1

# =============================================================================
# Metadata Keys
# =============================================================================

START_INDEX = "start_index"

END_INDEX = "end_index"

RESULT_COUNT = "result_count"

REMAINING = "remaining"

# =============================================================================
# Pagination Types
# =============================================================================

OFFSET_PAGINATION = "offset"

PAGE_NUMBER_PAGINATION = "page"

CURSOR_PAGINATION = "cursor"

# =============================================================================
# Supported Pagination Types
# =============================================================================

SUPPORTED_PAGINATION_TYPES = (
    OFFSET_PAGINATION,
    PAGE_NUMBER_PAGINATION,
    CURSOR_PAGINATION,
)

# =============================================================================
# Search Defaults
# =============================================================================

SEARCH_DEFAULT_PAGE = FIRST_PAGE

SEARCH_DEFAULT_OFFSET = DEFAULT_OFFSET

# =============================================================================
# Validation Limits
# =============================================================================

MIN_PAGE = 1

MIN_PAGE_SIZE = 1

MIN_LIMIT = 1

MIN_OFFSET = 0