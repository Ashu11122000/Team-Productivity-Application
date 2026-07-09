"""
Database seeding for the Team Productivity Platform.

Responsibilities:
- Seed initial application data
- Create default roles
- Create default administrator
- Safe to run multiple times

Usage:

    python -m app.db.seed
"""

from __future__ import annotations

from sqlalchemy import select

from ..core.logging import get_logger
from ..core.security import hash_password
from .session import SessionLocal
from ..models.role import Role
from ..models.user import User

logger = get_logger(__name__)


DEFAULT_ROLES = (
    "admin",
    "manager",
    "team_lead",
    "employee",
)


def seed_roles() -> None:
    """
    Create default application roles.
    """

    with SessionLocal() as db:
        created = 0

        for role_name in DEFAULT_ROLES:
            existing = db.scalar(
                select(Role).where(Role.name == role_name)
            )

            if existing:
                continue

            db.add(
                Role(
                    name=role_name,
                    description=f"Default {role_name} role",
                )
            )
            created += 1

        db.commit()

        logger.info("Roles seeded: %s", created)


def seed_admin() -> None:
    """
    Create the default administrator account.
    """

    with SessionLocal() as db:
        admin = db.scalar(
            select(User).where(
                User.email == "admin@teamproductivity.com"
            )
        )

        if admin:
            logger.info("Administrator already exists.")
            return

        admin_role = db.scalar(
            select(Role).where(Role.name == "admin")
        )

        if admin_role is None:
            raise RuntimeError(
                "Admin role not found. Seed roles first."
            )

        user = User(
            first_name="System",
            last_name="Administrator",
            email="admin@teamproductivity.com",
            password_hash=hash_password("Admin@123"),
            is_active=True,
            is_verified=True,
            role_id=admin_role.id,
        )

        db.add(user)
        db.commit()

        logger.info("Administrator account created.")


def seed() -> None:
    """
    Execute all database seeders.
    """

    logger.info("Starting database seeding...")

    seed_roles()
    seed_admin()

    logger.info("Database seeding completed successfully.")


if __name__ == "__main__":
    seed()