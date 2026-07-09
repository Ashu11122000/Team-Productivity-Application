"""
Database session configuration for the Team Productivity Platform.

Responsibilities:
- Create and configure the SQLAlchemy engine
- Manage database sessions
- Provide FastAPI database dependencies
- Configure connection pooling
- Support PostgreSQL via SQLAlchemy 2.x

Architecture:

    Next.js
        ↓
    FastAPI
        ↓
    SQLAlchemy ORM
        ↓
    PostgreSQL

This module is shared by:
- Authentication
- Users
- Notes
- Future FastAPI modules
"""

from __future__ import annotations

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)

# =============================================================================
# SQLAlchemy Engine
# =============================================================================

engine: Engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.APP_DEBUG,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
    pool_recycle=3600,
    pool_timeout=30,
)

# =============================================================================
# Session Factory
# =============================================================================

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)

# =============================================================================
# FastAPI Database Dependency
# =============================================================================

def get_db() -> Generator[Session, None, None]:
    """
    Provide a SQLAlchemy database session.

    Usage:
        db: Session = Depends(get_db)

    Guarantees:
    - One session per request
    - Automatic rollback on failure
    - Automatic cleanup
    """

    db: Session = SessionLocal()

    try:
        yield db

    except Exception:
        logger.exception("Database transaction rolled back.")
        db.rollback()
        raise

    finally:
        db.close()


# =============================================================================
# Helper Functions
# =============================================================================

def get_session() -> Session:
    """
    Create and return a standalone SQLAlchemy session.

    Useful for:
    - Background tasks
    - Celery workers
    - CLI scripts
    - Scheduled jobs
    """

    return SessionLocal()