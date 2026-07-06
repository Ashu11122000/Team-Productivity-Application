"""
Custom OpenAPI configuration for the Team Productivity Platform.

Responsibilities:
- Generate a custom OpenAPI schema
- Configure Swagger documentation
- Register JWT Bearer authentication
- Organize API tags
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi


def custom_openapi(app: FastAPI) -> dict:
    """
    Generate and cache the application's OpenAPI schema.
    """

    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        summary=(
            "A modern productivity platform built with "
            "FastAPI, NestJS, Next.js and Flutter."
        ),
        description="""
# Team Productivity Platform API

A production-ready REST API powering the Team Productivity Platform.

## Features

- Authentication
- User Management
- Notes
- Book References
- Tasks (via NestJS)
- Categories
- Tags
- Analytics
- Notifications
- Activity Logs

## Authentication

Most endpoints require a JWT Bearer Token.

Click **Authorize** in Swagger UI and enter:

Bearer <your_access_token>

Example:

Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...

## Architecture

FastAPI
- Authentication
- Users
- Notes
- Open Library Integration

NestJS
- Tasks
- Categories
- Tags
- Analytics
- Notifications
""",
        routes=app.routes,
        contact={
            "name": "Ashish Sharma",
            "email": "your-email@example.com",
        },
        license_info={
            "name": "MIT License",
        },
        tags=[
            {
                "name": "Authentication",
                "description": "User authentication APIs.",
            },
            {
                "name": "Users",
                "description": "User profile management.",
            },
            {
                "name": "Notes",
                "description": "Knowledge management APIs.",
            },
            {
                "name": "Books",
                "description": "Open Library integration.",
            },
            {
                "name": "Health",
                "description": "Application health endpoints.",
            },
        ],
    )

    openapi_schema.setdefault(
        "components",
        {},
    ).setdefault(
        "securitySchemes",
        {},
    )["BearerAuth"] = {
        "type": "http",
        "scheme": "bearer",
        "bearerFormat": "JWT",
    }

    openapi_schema["security"] = [
        {
            "BearerAuth": [],
        }
    ]

    app.openapi_schema = openapi_schema

    return app.openapi_schema


def setup_openapi(app: FastAPI) -> None:
    """
    Register the custom OpenAPI schema with the FastAPI application.
    """

    app.openapi = lambda: custom_openapi(app)