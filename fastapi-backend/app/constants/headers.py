"""
HTTP header constants.

This module centralizes standard HTTP headers, custom application headers,
proxy headers, CORS headers, cache headers, and security headers used
throughout the Team Productivity Platform.

It does not contain header values that are environment-specific.
"""

from __future__ import annotations

# =============================================================================
# Standard Request Headers
# =============================================================================

ACCEPT = "Accept"

ACCEPT_CHARSET = "Accept-Charset"

ACCEPT_ENCODING = "Accept-Encoding"

ACCEPT_LANGUAGE = "Accept-Language"

AUTHORIZATION = "Authorization"

CACHE_CONTROL = "Cache-Control"

CONNECTION = "Connection"

CONTENT_DISPOSITION = "Content-Disposition"

CONTENT_ENCODING = "Content-Encoding"

CONTENT_LANGUAGE = "Content-Language"

CONTENT_LENGTH = "Content-Length"

CONTENT_TYPE = "Content-Type"

COOKIE = "Cookie"

HOST = "Host"

IF_MATCH = "If-Match"

IF_MODIFIED_SINCE = "If-Modified-Since"

IF_NONE_MATCH = "If-None-Match"

IF_UNMODIFIED_SINCE = "If-Unmodified-Since"

LOCATION = "Location"

ORIGIN = "Origin"

PRAGMA = "Pragma"

RANGE = "Range"

REFERER = "Referer"

USER_AGENT = "User-Agent"

UPGRADE = "Upgrade"

VARY = "Vary"

VIA = "Via"

WARNING = "Warning"

# =============================================================================
# Standard Response Headers
# =============================================================================

DATE = "Date"

ETAG = "ETag"

EXPIRES = "Expires"

LAST_MODIFIED = "Last-Modified"

LINK = "Link"

RETRY_AFTER = "Retry-After"

SERVER = "Server"

SET_COOKIE = "Set-Cookie"

TRANSFER_ENCODING = "Transfer-Encoding"

WWW_AUTHENTICATE = "WWW-Authenticate"

# =============================================================================
# Proxy Headers
# =============================================================================

X_FORWARDED_FOR = "X-Forwarded-For"

X_FORWARDED_HOST = "X-Forwarded-Host"

X_FORWARDED_PROTO = "X-Forwarded-Proto"

X_FORWARDED_PORT = "X-Forwarded-Port"

X_REAL_IP = "X-Real-IP"

FORWARDED = "Forwarded"

# =============================================================================
# Application Headers
# =============================================================================

X_REQUEST_ID = "X-Request-ID"

X_CORRELATION_ID = "X-Correlation-ID"

X_PROCESS_TIME = "X-Process-Time"

X_RESPONSE_TIME = "X-Response-Time"

X_API_VERSION = "X-API-Version"

X_REQUEST_START = "X-Request-Start"

X_TRACE_ID = "X-Trace-ID"

X_SPAN_ID = "X-Span-ID"

# =============================================================================
# Rate Limiting Headers
# =============================================================================

X_RATE_LIMIT_LIMIT = "X-RateLimit-Limit"

X_RATE_LIMIT_REMAINING = "X-RateLimit-Remaining"

X_RATE_LIMIT_RESET = "X-RateLimit-Reset"

RETRY_AFTER_HEADER = "Retry-After"

# =============================================================================
# Pagination Headers
# =============================================================================

X_TOTAL_COUNT = "X-Total-Count"

X_PAGE = "X-Page"

X_PAGE_SIZE = "X-Page-Size"

X_TOTAL_PAGES = "X-Total-Pages"

# =============================================================================
# CORS Headers
# =============================================================================

ACCESS_CONTROL_ALLOW_ORIGIN = "Access-Control-Allow-Origin"

ACCESS_CONTROL_ALLOW_HEADERS = "Access-Control-Allow-Headers"

ACCESS_CONTROL_ALLOW_METHODS = "Access-Control-Allow-Methods"

ACCESS_CONTROL_ALLOW_CREDENTIALS = (
    "Access-Control-Allow-Credentials"
)

ACCESS_CONTROL_EXPOSE_HEADERS = (
    "Access-Control-Expose-Headers"
)

ACCESS_CONTROL_MAX_AGE = "Access-Control-Max-Age"

ACCESS_CONTROL_REQUEST_HEADERS = (
    "Access-Control-Request-Headers"
)

ACCESS_CONTROL_REQUEST_METHOD = (
    "Access-Control-Request-Method"
)

# =============================================================================
# Security Headers
# =============================================================================

STRICT_TRANSPORT_SECURITY = (
    "Strict-Transport-Security"
)

CONTENT_SECURITY_POLICY = (
    "Content-Security-Policy"
)

X_CONTENT_TYPE_OPTIONS = (
    "X-Content-Type-Options"
)

X_FRAME_OPTIONS = "X-Frame-Options"

X_XSS_PROTECTION = "X-XSS-Protection"

REFERRER_POLICY = "Referrer-Policy"

PERMISSIONS_POLICY = "Permissions-Policy"

CROSS_ORIGIN_OPENER_POLICY = (
    "Cross-Origin-Opener-Policy"
)

CROSS_ORIGIN_RESOURCE_POLICY = (
    "Cross-Origin-Resource-Policy"
)

CROSS_ORIGIN_EMBEDDER_POLICY = (
    "Cross-Origin-Embedder-Policy"
)

# =============================================================================
# WebSocket Headers
# =============================================================================

SEC_WEBSOCKET_KEY = "Sec-WebSocket-Key"

SEC_WEBSOCKET_VERSION = "Sec-WebSocket-Version"

SEC_WEBSOCKET_ACCEPT = "Sec-WebSocket-Accept"

SEC_WEBSOCKET_PROTOCOL = "Sec-WebSocket-Protocol"

SEC_WEBSOCKET_EXTENSIONS = (
    "Sec-WebSocket-Extensions"
)

# =============================================================================
# File Upload Headers
# =============================================================================

CONTENT_RANGE = "Content-Range"

CONTENT_MD5 = "Content-MD5"

# =============================================================================
# Common Header Values
# =============================================================================

NO_CACHE = "no-cache"

NO_STORE = "no-store"

MUST_REVALIDATE = "must-revalidate"

PRIVATE = "private"

PUBLIC = "public"

MAX_AGE = "max-age"

KEEP_ALIVE = "keep-alive"

CLOSE = "close"

CHUNKED = "chunked"

GZIP = "gzip"

DEFLATE = "deflate"

BR = "br"

IDENTITY = "identity"