"""
Application-wide enumerations.

This package centralizes all enums used across the Team Productivity Platform to eliminate 
magic strings and provide a single SOurce of truth for domain-specific values.

Enums defined here are shared across:
- SQLAlchemy Models
- Pydantic Schemas
- Repositories
- Services
- FastAPI Dependencies
- API Routers
- Background Tasks
- Event Handlers
- Search Components
- Storage Providers
- Audit Logging

Guidelines
----------
- Prefer StrEnum for values stored in the database or serialized in APIs.
- Keep enums focused on a single domain.
- Avoid embedding business logic inside enums.
- Import enums from this package instead of hardcoding strings.
"""

from app.enums.role import Role

__all__: list[str] = [
    "RoleType",
]