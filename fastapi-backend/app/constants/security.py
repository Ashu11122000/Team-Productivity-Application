"""
Security-related constants.

This module centralizes reusable security constants used throughout
the Team Productivity Platform.

Environment-specific security configuration such as SECRET_KEY,
JWT_SECRET_KEY, JWT_ALGORITHM, token expiration times, etc. are
loaded from app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Authentication Schemes
# =============================================================================

BEARER = "Bearer"

BASIC = "Basic"

API_KEY = "ApiKey"

# =============================================================================
# Token Types
# =============================================================================

ACCESS_TOKEN = "access"

REFRESH_TOKEN = "refresh"

PASSWORD_RESET_TOKEN = "password_reset"

EMAIL_VERIFICATION_TOKEN = "email_verification"

API_TOKEN = "api"

# =============================================================================
# JWT Claims
# =============================================================================

CLAIM_SUB = "sub"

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
# Authorization Headers
# =============================================================================

AUTHORIZATION_HEADER = "Authorization"

WWW_AUTHENTICATE_HEADER = "WWW-Authenticate"

BEARER_PREFIX = "Bearer "

# =============================================================================
# Password Hashing
# =============================================================================

ARGON2 = "argon2"

BCRYPT = "bcrypt"

PBKDF2 = "pbkdf2"

DEFAULT_PASSWORD_HASHER = ARGON2

# =============================================================================
# Password Policy
# =============================================================================

MIN_PASSWORD_LENGTH = 8

MAX_PASSWORD_LENGTH = 128

MIN_PASSWORD_HISTORY = 5

MAX_LOGIN_ATTEMPTS = 5

ACCOUNT_LOCK_MINUTES = 15

# =============================================================================
# One-Time Password (OTP)
# =============================================================================

OTP_NUMERIC = "numeric"

OTP_ALPHANUMERIC = "alphanumeric"

DEFAULT_OTP_LENGTH = 6

DEFAULT_OTP_ISSUER = "Team Productivity Platform"

# =============================================================================
# Multi-Factor Authentication (Future)
# =============================================================================

TOTP = "totp"

SMS = "sms"

EMAIL = "email"

AUTHENTICATOR_APP = "authenticator_app"

BACKUP_CODES = "backup_codes"

# =============================================================================
# Session Types
# =============================================================================

WEB_SESSION = "web"

MOBILE_SESSION = "mobile"

API_SESSION = "api"

# =============================================================================
# Cookie Names
# =============================================================================

ACCESS_TOKEN_COOKIE = "access_token"

REFRESH_TOKEN_COOKIE = "refresh_token"

SESSION_COOKIE = "session"

CSRF_COOKIE = "csrf_token"

# =============================================================================
# Cookie Settings
# =============================================================================

COOKIE_PATH = "/"

COOKIE_SAMESITE_LAX = "lax"

COOKIE_SAMESITE_STRICT = "strict"

COOKIE_SAMESITE_NONE = "none"

# =============================================================================
# CSRF
# =============================================================================

CSRF_HEADER = "X-CSRF-Token"

CSRF_COOKIE_NAME = "csrf_token"

CSRF_FORM_FIELD = "csrf_token"

# =============================================================================
# Security Headers
# =============================================================================

HEADER_HSTS = "Strict-Transport-Security"

HEADER_CSP = "Content-Security-Policy"

HEADER_FRAME_OPTIONS = "X-Frame-Options"

HEADER_CONTENT_TYPE_OPTIONS = "X-Content-Type-Options"

HEADER_XSS_PROTECTION = "X-XSS-Protection"

HEADER_REFERRER_POLICY = "Referrer-Policy"

HEADER_PERMISSIONS_POLICY = "Permissions-Policy"

# =============================================================================
# Security Header Values
# =============================================================================

DENY = "DENY"

SAMEORIGIN = "SAMEORIGIN"

NOSNIFF = "nosniff"

BLOCK = "1; mode=block"

NO_REFERRER = "no-referrer"

# =============================================================================
# Encryption Algorithms
# =============================================================================

AES_256 = "AES-256"

RSA_2048 = "RSA-2048"

RSA_4096 = "RSA-4096"

# =============================================================================
# Signature Algorithms
# =============================================================================

HS256 = "HS256"

HS384 = "HS384"

HS512 = "HS512"

RS256 = "RS256"

ES256 = "ES256"

# =============================================================================
# API Key Prefixes
# =============================================================================

PUBLIC_KEY_PREFIX = "pk_"

SECRET_KEY_PREFIX = "sk_"

# =============================================================================
# Audit Events
# =============================================================================

LOGIN = "login"

LOGOUT = "logout"

REGISTER = "register"

PASSWORD_CHANGE = "password_change"

PASSWORD_RESET = "password_reset"

EMAIL_VERIFICATION = "email_verification"

TOKEN_REFRESH = "token_refresh"

ACCOUNT_LOCK = "account_lock"

ACCOUNT_UNLOCK = "account_unlock"

# =============================================================================
# Security Levels
# =============================================================================

LOW = "low"

MEDIUM = "medium"

HIGH = "high"

CRITICAL = "critical"

# =============================================================================
# Common Metadata Keys
# =============================================================================

TOKEN = "token"

TOKEN_TYPE = "token_type"

SESSION_ID = "session_id"

DEVICE_ID = "device_id"

FINGERPRINT = "fingerprint"

IP_ADDRESS = "ip_address"

USER_AGENT = "user_agent"

ISSUER = "issuer"

AUDIENCE = "audience"

EXPIRES_AT = "expires_at"