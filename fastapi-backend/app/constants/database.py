"""
Database-related constants.

This module centralizes reusable database constants used throughout
the application.

Environment-specific database configuration (DATABASE_URL,
DATABASE_HOST, DATABASE_PORT, etc.) is loaded from
app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Database Engine
# =============================================================================

POSTGRESQL = "postgresql"

SQLITE = "sqlite"

MYSQL = "mysql"

# =============================================================================
# Default Schema
# =============================================================================

DEFAULT_SCHEMA = "public"

# =============================================================================
# Common Table Names
# =============================================================================

USERS_TABLE = "users"

USER_PREFERENCES_TABLE = "user_preferences"

USER_SESSIONS_TABLE = "user_sessions"

NOTES_TABLE = "notes"

BOOK_REFERENCES_TABLE = "book_references"

REFRESH_TOKENS_TABLE = "refresh_tokens"

EMAIL_VERIFICATION_TOKENS_TABLE = "email_verification_tokens"

PASSWORD_RESET_TOKENS_TABLE = "password_reset_tokens"

# =============================================================================
# Common Primary Key
# =============================================================================

PRIMARY_KEY = "id"

# =============================================================================
# Common Timestamp Columns
# =============================================================================

CREATED_AT = "created_at"

UPDATED_AT = "updated_at"

DELETED_AT = "deleted_at"

ARCHIVED_AT = "archived_at"

# =============================================================================
# Common Boolean Columns
# =============================================================================

IS_ACTIVE = "is_active"

IS_ARCHIVED = "is_archived"

IS_DELETED = "is_deleted"

IS_VERIFIED = "is_verified"

# =============================================================================
# Audit Columns
# =============================================================================

CREATED_BY = "created_by"

UPDATED_BY = "updated_by"

DELETED_BY = "deleted_by"

# =============================================================================
# Common Foreign Keys
# =============================================================================

USER_ID = "user_id"

NOTE_ID = "note_id"

BOOK_ID = "book_id"

SESSION_ID = "session_id"

TOKEN_ID = "token_id"

# =============================================================================
# Ordering
# =============================================================================

ASCENDING = "asc"

DESCENDING = "desc"

DEFAULT_ORDER_BY = CREATED_AT

DEFAULT_ORDER_DIRECTION = DESCENDING

# =============================================================================
# Soft Delete
# =============================================================================

SOFT_DELETE_ENABLED = True

SOFT_DELETE_FIELD = DELETED_AT

# =============================================================================
# Archive
# =============================================================================

ARCHIVE_ENABLED = True

ARCHIVE_FIELD = ARCHIVED_AT

# =============================================================================
# Transaction States
# =============================================================================

TRANSACTION_BEGIN = "BEGIN"

TRANSACTION_COMMIT = "COMMIT"

TRANSACTION_ROLLBACK = "ROLLBACK"

# =============================================================================
# Batch Operations
# =============================================================================

DEFAULT_BATCH_SIZE = 100

MAX_BATCH_SIZE = 1000

# =============================================================================
# Pagination Defaults
# =============================================================================

DEFAULT_OFFSET = 0

DEFAULT_LIMIT = 10

# =============================================================================
# SQL Operators
# =============================================================================

EQUAL = "="

NOT_EQUAL = "!="

GREATER_THAN = ">"

GREATER_THAN_EQUAL = ">="

LESS_THAN = "<"

LESS_THAN_EQUAL = "<="

LIKE = "LIKE"

ILIKE = "ILIKE"

IN = "IN"

NOT_IN = "NOT IN"

IS = "IS"

IS_NOT = "IS NOT"

BETWEEN = "BETWEEN"

# =============================================================================
# Common SQL Functions
# =============================================================================

COUNT = "COUNT"

SUM = "SUM"

AVG = "AVG"

MIN = "MIN"

MAX = "MAX"

DISTINCT = "DISTINCT"

# =============================================================================
# Constraint Names
# =============================================================================

PRIMARY_KEY_SUFFIX = "_pkey"

FOREIGN_KEY_SUFFIX = "_fkey"

UNIQUE_SUFFIX = "_key"

INDEX_SUFFIX = "_idx"

CHECK_SUFFIX = "_check"

# =============================================================================
# Migration
# =============================================================================

ALEMBIC_VERSION_TABLE = "alembic_version"

# =============================================================================
# Isolation Levels
# =============================================================================

READ_COMMITTED = "READ COMMITTED"

REPEATABLE_READ = "REPEATABLE READ"

SERIALIZABLE = "SERIALIZABLE"

# =============================================================================
# Metadata Keys
# =============================================================================

DATABASE = "database"

TABLE = "table"

COLUMN = "column"

INDEX = "index"

CONSTRAINT = "constraint"

SCHEMA = "schema"

# =============================================================================
# Common Query Results
# =============================================================================

ROW_COUNT = "row_count"

AFFECTED_ROWS = "affected_rows"

LAST_INSERT_ID = "last_insert_id"