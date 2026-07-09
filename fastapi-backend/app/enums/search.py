"""
Search-related enumerations.

These enums define the business rules for searching, filtering,
sorting, and indexing throughout the Team Productivity Platform.

Shared across:

- Search Service
- Repository Layer
- SQLAlchemy Queries
- API Routers
- Pydantic Schemas
- Analytics
- Future Elasticsearch/OpenSearch Integration
"""

from enum import StrEnum


class SearchScope(StrEnum):
    """Supported search scopes."""

    ALL = "all"
    USERS = "users"
    NOTES = "notes"
    BOOKS = "books"
    CATEGORIES = "categories"
    TAGS = "tags"
    COMMENTS = "comments"
    ATTACHMENTS = "attachments"
    PROJECTS = "projects"
    TEAMS = "teams"
    WORKSPACES = "workspaces"
    TASKS = "tasks"
    NOTIFICATIONS = "notifications"
    ACTIVITIES = "activities"


class SearchMode(StrEnum):
    """Search execution mode."""

    SIMPLE = "simple"
    ADVANCED = "advanced"
    FULL_TEXT = "full_text"
    FUZZY = "fuzzy"
    EXACT = "exact"


class SearchOperator(StrEnum):
    """Logical search operators."""

    AND = "and"
    OR = "or"
    NOT = "not"


class SearchField(StrEnum):
    """Common searchable fields."""

    TITLE = "title"
    NAME = "name"
    DESCRIPTION = "description"
    CONTENT = "content"
    EMAIL = "email"
    USERNAME = "username"
    TAG = "tag"
    CATEGORY = "category"
    STATUS = "status"
    PRIORITY = "priority"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"


class SearchSortField(StrEnum):
    """Supported search sorting fields."""

    RELEVANCE = "relevance"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    TITLE = "title"
    NAME = "name"
    PRIORITY = "priority"


class SearchSortOrder(StrEnum):
    """Sorting direction."""

    ASC = "asc"
    DESC = "desc"


class SearchFilterOperator(StrEnum):
    """Supported filter operators."""

    EQUALS = "equals"
    NOT_EQUALS = "not_equals"
    CONTAINS = "contains"
    STARTS_WITH = "starts_with"
    ENDS_WITH = "ends_with"
    GREATER_THAN = "greater_than"
    GREATER_THAN_OR_EQUAL = "greater_than_or_equal"
    LESS_THAN = "less_than"
    LESS_THAN_OR_EQUAL = "less_than_or_equal"
    BETWEEN = "between"
    IN = "in"
    NOT_IN = "not_in"
    IS_NULL = "is_null"
    IS_NOT_NULL = "is_not_null"


class SearchIndexStatus(StrEnum):
    """Search index status."""

    PENDING = "pending"
    INDEXING = "indexing"
    INDEXED = "indexed"
    FAILED = "failed"
    REMOVED = "removed"


class SearchSuggestionType(StrEnum):
    """Autocomplete suggestion source."""

    HISTORY = "history"
    TRENDING = "trending"
    RECENT = "recent"
    POPULAR = "popular"
    RECOMMENDED = "recommended"


class SearchResultType(StrEnum):
    """Search result entity type."""

    USER = "user"
    NOTE = "note"
    BOOK = "book"
    CATEGORY = "category"
    TAG = "tag"
    COMMENT = "comment"
    ATTACHMENT = "attachment"
    TASK = "task"
    PROJECT = "project"
    TEAM = "team"
    WORKSPACE = "workspace"
    NOTIFICATION = "notification"


class SearchHighlightMode(StrEnum):
    """Result highlighting strategy."""

    NONE = "none"
    SNIPPET = "snippet"
    FULL = "full"