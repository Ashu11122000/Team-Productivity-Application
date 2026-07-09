"""
Authentication and authorization constants.

This module centralizes reusable authentication-related constants used
throughout the FastAPI backend.

Environment-specific configuration such as JWT_SECRET_KEY,
JWT_ALGORITHM, expiration durations, etc. are loaded from
app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Authentication Schemes
# =============================================================================

BEARER_SCHEME = "Bearer"

BASIC_SCHEME = "Basic"

API_KEY_SCHEME = "ApiKey"

# =============================================================================
# Authorization Header
# =============================================================================

AUTHORIZATION_HEADER = "Authorization"

WWW_AUTHENTICATE_HEADER = "WWW-Authenticate"

BEARER_PREFIX = "Bearer "

# =============================================================================
# JWT Token Types
# =============================================================================

ACCESS_TOKEN = "access"

REFRESH_TOKEN = "refresh"

PASSWORD_RESET_TOKEN = "password_reset"

EMAIL_VERIFICATION_TOKEN = "email_verification"

API_TOKEN = "api"

# =============================================================================
# JWT Claims
# =============================================================================

CLAIM_SUBJECT = "sub"

CLAIM_USER_ID = "user_id"

CLAIM_EMAIL = "email"

CLAIM_ROLE = "role"

CLAIM_TYPE = "type"

CLAIM_ISSUER = "iss"

CLAIM_AUDIENCE = "aud"

CLAIM_ISSUED_AT = "iat"

CLAIM_NOT_BEFORE = "nbf"

CLAIM_EXPIRES_AT = "exp"

CLAIM_JWT_ID = "jti"

# =============================================================================
# User Roles
# =============================================================================

ROLE_ADMIN = "admin"

ROLE_MANAGER = "manager"

ROLE_TEAM_LEAD = "team_lead"

ROLE_EMPLOYEE = "employee"

ROLE_USER = "user"

DEFAULT_ROLE = ROLE_USER

# =============================================================================
# Authentication Providers
# =============================================================================

PROVIDER_LOCAL = "local"

PROVIDER_GOOGLE = "google"

PROVIDER_GITHUB = "github"

# =============================================================================
# Session Types
# =============================================================================

WEB_SESSION = "web"

MOBILE_SESSION = "mobile"

API_SESSION = "api"

# =============================================================================
# Login Methods
# =============================================================================

LOGIN_EMAIL = "email"

LOGIN_USERNAME = "username"

LOGIN_GOOGLE = "google"

# =============================================================================
# Password Rules
# =============================================================================

MIN_PASSWORD_LENGTH = 8

MAX_PASSWORD_LENGTH = 128

PASSWORD_HISTORY_LIMIT = 5

MAX_LOGIN_ATTEMPTS = 5

ACCOUNT_LOCK_DURATION_MINUTES = 15

# =============================================================================
# Verification Status
# =============================================================================

EMAIL_VERIFIED = "verified"

EMAIL_PENDING = "pending"

EMAIL_UNVERIFIED = "unverified"

# =============================================================================
# Account Status
# =============================================================================

ACCOUNT_ACTIVE = "active"

ACCOUNT_INACTIVE = "inactive"

ACCOUNT_SUSPENDED = "suspended"

ACCOUNT_LOCKED = "locked"

ACCOUNT_DELETED = "deleted"

# =============================================================================
# Security Headers
# =============================================================================

CACHE_CONTROL = "Cache-Control"

PRAGMA = "Pragma"

EXPIRES = "Expires"

NO_CACHE = "no-cache"

NO_STORE = "no-store"

# =============================================================================
# Cookie Names (Future)
# =============================================================================

ACCESS_TOKEN_COOKIE = "access_token"

REFRESH_TOKEN_COOKIE = "refresh_token"

SESSION_COOKIE = "session_id"

CSRF_COOKIE = "csrf_token"

# =============================================================================
# CSRF
# =============================================================================

CSRF_HEADER = "X-CSRF-Token"

CSRF_COOKIE_NAME = "csrf_token"

# =============================================================================
# Two-Factor Authentication (Future)
# =============================================================================

TOTP_PROVIDER = "totp"

RECOVERY_CODE_LENGTH = 10

RECOVERY_CODES_COUNT = 10

# =============================================================================
# OTP
# =============================================================================

OTP_LENGTH = 6

OTP_NUMERIC = "numeric"

OTP_ALPHANUMERIC = "alphanumeric"

# =============================================================================
# Token Prefixes (Redis / Cache)
# =============================================================================

ACCESS_TOKEN_PREFIX = "access"

REFRESH_TOKEN_PREFIX = "refresh"

PASSWORD_RESET_PREFIX = "password_reset"

EMAIL_VERIFICATION_PREFIX = "email_verification"

OTP_PREFIX = "otp"

# =============================================================================
# OAuth Scopes (Future)
# =============================================================================

SCOPE_READ = "read"

SCOPE_WRITE = "write"

SCOPE_ADMIN = "admin"

# =============================================================================
# Authentication Messages
# =============================================================================

LOGIN_SUCCESS = "Login successful."

LOGOUT_SUCCESS = "Logout successful."

PASSWORD_CHANGED = "Password changed successfully."

PASSWORD_RESET_SENT = "Password reset email sent."

EMAIL_VERIFIED_SUCCESS = "Email verified successfully."

ACCOUNT_CREATED = "Account created successfully."

# =============================================================================
# Authentication Error Codes
# =============================================================================

INVALID_CREDENTIALS = "invalid_credentials"

INVALID_TOKEN = "invalid_token"

TOKEN_EXPIRED = "token_expired"

TOKEN_REVOKED = "token_revoked"

INSUFFICIENT_PERMISSIONS = "insufficient_permissions"

EMAIL_NOT_VERIFIED = "email_not_verified"

ACCOUNT_DISABLED = "account_disabled"

ACCOUNT_LOCKED_ERROR = "account_locked"

USER_NOT_FOUND = "user_not_found"