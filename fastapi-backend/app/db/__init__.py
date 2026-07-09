"""
Database package for the Team Productivity Platform.

This package provides the SQLAlchemy ORM foundation and database
session management used throughout the FastAPI backend.

Exports:
- Base: Base declarative model
- engine: SQLAlchemy engine
- SessionLocal: Database session factory
- get_db: FastAPI database dependency
- get_session: Standalone database session helper
"""

from app.db.base import Base
from app.db.session import (
    SessionLocal,
    engine,
    get_db,
    get_session,
)

__all__ = [
    "Base",
    "engine",
    "SessionLocal",
    "get_db",
    "get_session",
]