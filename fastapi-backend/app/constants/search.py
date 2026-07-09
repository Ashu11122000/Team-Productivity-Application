"""
Search-related constants.

This module centralizes reusable constants for searching, filtering,
sorting, indexing, and query processing used throughout the
Team Productivity Platform.

Environment-specific values such as FUZZY_SEARCH_THRESHOLD,
DEFAULT_PAGE_SIZE, and MAX_PAGE_SIZE are loaded from
app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Search Types
# =============================================================================

GLOBAL_SEARCH = "global"

FULL_TEXT_SEARCH = "full_text"

FUZZY_SEARCH = "fuzzy"

EXACT_SEARCH = "exact"

PREFIX_SEARCH = "prefix"

SEMANTIC_SEARCH = "semantic"

# =============================================================================
# Search Targets
# =============================================================================

USERS = "users"

NOTES = "notes"

BOOKS = "books"

FILES = "files"

# =============================================================================
# Search Parameters
# =============================================================================

QUERY = "query"

KEYWORD = "keyword"

FILTER = "filter"

SORT = "sort"

ORDER = "order"

FIELDS = "fields"

PAGE = "page"

PAGE_SIZE = "page_size"

LIMIT = "limit"

OFFSET = "offset"

# =============================================================================
# Sorting
# =============================================================================

ASCENDING = "asc"

DESCENDING = "desc"

DEFAULT_SORT_ORDER = DESCENDING

# =============================================================================
# Sort Fields
# =============================================================================

CREATED_AT = "created_at"

UPDATED_AT = "updated_at"

TITLE = "title"

NAME = "name"

EMAIL = "email"

RELEVANCE = "relevance"

SCORE = "score"

# =============================================================================
# Search Operators
# =============================================================================

AND = "AND"

OR = "OR"

NOT = "NOT"

# =============================================================================
# Match Types
# =============================================================================

EXACT = "exact"

PARTIAL = "partial"

CONTAINS = "contains"

STARTS_WITH = "starts_with"

ENDS_WITH = "ends_with"

REGEX = "regex"

# =============================================================================
# Search Fields (Common)
# =============================================================================

ID = "id"

TITLE_FIELD = "title"

DESCRIPTION = "description"

CONTENT = "content"

SUMMARY = "summary"

AUTHOR = "author"

USERNAME = "username"

FIRST_NAME = "first_name"

LAST_NAME = "last_name"

# =============================================================================
# Filters
# =============================================================================

STATUS = "status"

TYPE = "type"

CATEGORY = "category"

TAG = "tag"

OWNER = "owner"

VISIBILITY = "visibility"

DATE_FROM = "date_from"

DATE_TO = "date_to"

# =============================================================================
# Search Status
# =============================================================================

PENDING = "pending"

RUNNING = "running"

COMPLETED = "completed"

FAILED = "failed"

# =============================================================================
# Search Engines
# =============================================================================

DATABASE = "database"

OPEN_LIBRARY = "open_library"

ELASTICSEARCH = "elasticsearch"

MEILISEARCH = "meilisearch"

# =============================================================================
# Index Names
# =============================================================================

USER_INDEX = "users"

NOTE_INDEX = "notes"

BOOK_INDEX = "books"

FILE_INDEX = "files"

# =============================================================================
# Highlighting
# =============================================================================

HIGHLIGHT_PRE_TAG = "<mark>"

HIGHLIGHT_POST_TAG = "</mark>"

# =============================================================================
# Ranking
# =============================================================================

HIGH = "high"

MEDIUM = "medium"

LOW = "low"

# =============================================================================
# Metadata Keys
# =============================================================================

SEARCH_TIME = "search_time"

TOTAL_RESULTS = "total_results"

CURRENT_PAGE = "current_page"

TOTAL_PAGES = "total_pages"

RESULTS = "results"

QUERY_TIME = "query_time"

SCORE_FIELD = "score"

# =============================================================================
# Future AI Search
# =============================================================================

EMBEDDING = "embedding"

VECTOR = "vector"

SIMILARITY = "similarity"

COSINE = "cosine"

EUCLIDEAN = "euclidean"

DOT_PRODUCT = "dot_product"

# =============================================================================
# Search Actions
# =============================================================================

SEARCH = "search"

INDEX = "index"

REINDEX = "reindex"

DELETE_INDEX = "delete_index"

REFRESH_INDEX = "refresh_index"

OPTIMIZE_INDEX = "optimize_index"

# =============================================================================
# Supported Search Types
# =============================================================================

SUPPORTED_SEARCH_TYPES = (
    GLOBAL_SEARCH,
    FULL_TEXT_SEARCH,
    FUZZY_SEARCH,
    EXACT_SEARCH,
    PREFIX_SEARCH,
    SEMANTIC_SEARCH,
)

# =============================================================================
# Supported Search Targets
# =============================================================================

SUPPORTED_SEARCH_TARGETS = (
    USERS,
    NOTES,
    BOOKS,
    FILES,
)