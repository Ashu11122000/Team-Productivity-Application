"""
Security utilities for password hashing and JWT authentication.

Responsibilities:
- Password hashing & verification
- Access token creation
- Refresh token creation
- JWT decoding & validation
"""

from datetime import datetime, timedelta, timezone
from typing import Any
from uuid import uuid4

from fastapi import HTTPException, status
from jose import JWTError, jwt
from pwdlib import PasswordHash
from app.constants import security

from app.core.config import settings

# ---------------------------------------------------------------------
# Password Hashing
# ---------------------------------------------------------------------

password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """
    Hash a plain-text password using Argon2.
    """
    return password_hash.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str,
) -> bool:
    """
    Verify a plain-text password against its stored hash.
    """
    return password_hash.verify(
        plain_password,
        hashed_password,
    )


# ---------------------------------------------------------------------
# JWT Token Creation
# ---------------------------------------------------------------------


def _create_token(
    *,
    user_id: str,
    email: str,
    role: str,
    expires_delta: timedelta,
    token_type: str,
) -> str:
    """
    Internal helper to generate JWT tokens.
    """

    now = datetime.now(timezone.utc)
    expire = now + expires_delta

    payload = {
    security.CLAIM_SUB: email,
    security.CLAIM_USER_ID: user_id,
    security.CLAIM_ROLE: role,
    security.CLAIM_TYPE: token_type,
    security.CLAIM_ISSUER: settings.JWT_ISSUER,
    security.CLAIM_AUDIENCE: settings.JWT_AUDIENCE,
    security.CLAIM_ISSUED_AT: now,
    security.CLAIM_NOT_BEFORE: now,
    security.CLAIM_EXPIRES_AT: expire,
    security.CLAIM_JWT_ID: str(uuid4()),
}

    return jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )


def create_access_token(
    user_id: str,
    email: str,
    role: str,
) -> str:
    """
    Create a JWT access token.
    """

    return _create_token(
        user_id=user_id,
        email=email,
        role=role,
        expires_delta=timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        ),
        token_type=security.ACCESS_TOKEN,
    )


def create_refresh_token(
    user_id: str,
    email: str,
    role: str,
) -> str:
    """
    Create a JWT refresh token.
    """

    return _create_token(
        user_id=user_id,
        email=email,
        role=role,
        expires_delta=timedelta(
            days=settings.REFRESH_TOKEN_EXPIRE_DAYS
        ),
        token_type="refresh",
    )


# ---------------------------------------------------------------------
# JWT Token Validation
# ---------------------------------------------------------------------


def decode_token(
    token: str,
) -> dict[str, Any]:
    """
    Decode and validate a JWT token.

    Compatible with both FastAPI and NestJS authentication.
    """

    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
            issuer=settings.JWT_ISSUER,
            audience=settings.JWT_AUDIENCE,
        )

        return payload

    except JWTError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token.",
            headers={
                "WWW-Authenticate": "Bearer",
            },
        ) from exc


def decode_access_token(
    token: str,
) -> dict[str, Any]:
    """
    Decode and validate an access token.
    """

    payload = decode_token(token)

    if payload.get("type") != "access":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid access token.",
            headers={
                "WWW-Authenticate": "Bearer",
            },
        )

    return payload


def decode_refresh_token(
    token: str,
) -> dict[str, Any]:
    """
    Decode and validate a refresh token.
    """

    payload = decode_token(token)

    if payload.get("type") != "refresh":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token.",
            headers={
                "WWW-Authenticate": "Bearer",
            },
        )

    return payload


# ---------------------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------------------


def get_token_subject(
    payload: dict[str, Any],
) -> str:
    """
    Return the token subject (email).
    """

    subject = payload.get("sub")

    if not subject:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token subject missing.",
        )

    return str(subject)


def get_token_user_id(
    payload: dict[str, Any],
) -> str:
    """
    Return the authenticated user's ID.
    """

    user_id = payload.get("user_id")

    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User ID missing from token.",
        )

    return str(user_id)


def get_token_role(
    payload: dict[str, Any],
) -> str:
    """
    Return the authenticated user's role.
    """

    role = payload.get("role")

    if not role:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User role missing from token.",
        )

    return str(role)