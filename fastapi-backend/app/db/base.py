"""
Base SQLAlchemy model for the Team Productivity Platform.

Responsibilities:
- Acts as the root ORM model for all database entities
- Provides shared SQLAlchemy metadata
- Provides consistent naming conventions for constraints
- Used by Alembic migrations
- Shared across:
    - Authentication
    - Users
    - Notes
    - Future FastAPI modules

Ownership:
- FastAPI owns the database schema for:
    - Users
    - Notes

Architecture:

    FastAPI
        ↓
    SQLAlchemy ORM
        ↓
    PostgreSQL
"""

from __future__ import annotations

from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase


# =============================================================================
# Naming Convention
# =============================================================================

NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


metadata = MetaData(
    naming_convention=NAMING_CONVENTION,
)


# =============================================================================
# Base ORM Model
# =============================================================================

class Base(DeclarativeBase):
    """
    Base class for all SQLAlchemy ORM models.

    All database models in the Team Productivity Platform
    should inherit from this class.
    """

    metadata = metadata