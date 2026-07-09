"""
MIME type constants.

This module centralizes all MIME (media) types used throughout
the Team Productivity Platform.

These constants are shared across:

- File uploads
- File downloads
- Email attachments
- HTTP responses
- Open Library integration
- Static files
- Image processing
"""

from __future__ import annotations

# =============================================================================
# Wildcards
# =============================================================================

ANY = "*/*"

IMAGE_ANY = "image/*"

AUDIO_ANY = "audio/*"

VIDEO_ANY = "video/*"

TEXT_ANY = "text/*"

APPLICATION_ANY = "application/*"

# =============================================================================
# Text
# =============================================================================

TEXT_PLAIN = "text/plain"

TEXT_HTML = "text/html"

TEXT_CSS = "text/css"

TEXT_CSV = "text/csv"

TEXT_XML = "text/xml"

TEXT_MARKDOWN = "text/markdown"

# =============================================================================
# Application
# =============================================================================

APPLICATION_JSON = "application/json"

APPLICATION_XML = "application/xml"

APPLICATION_YAML = "application/yaml"

APPLICATION_PDF = "application/pdf"

APPLICATION_ZIP = "application/zip"

APPLICATION_GZIP = "application/gzip"

APPLICATION_OCTET_STREAM = "application/octet-stream"

APPLICATION_FORM_URLENCODED = (
    "application/x-www-form-urlencoded"
)

MULTIPART_FORM_DATA = "multipart/form-data"

# =============================================================================
# Microsoft Office
# =============================================================================

APPLICATION_MSWORD = "application/msword"

APPLICATION_DOCX = (
    "application/vnd.openxmlformats-officedocument."
    "wordprocessingml.document"
)

APPLICATION_XLS = "application/vnd.ms-excel"

APPLICATION_XLSX = (
    "application/vnd.openxmlformats-officedocument."
    "spreadsheetml.sheet"
)

APPLICATION_PPT = "application/vnd.ms-powerpoint"

APPLICATION_PPTX = (
    "application/vnd.openxmlformats-officedocument."
    "presentationml.presentation"
)

# =============================================================================
# OpenDocument
# =============================================================================

APPLICATION_ODT = (
    "application/vnd.oasis.opendocument.text"
)

APPLICATION_ODS = (
    "application/vnd.oasis.opendocument.spreadsheet"
)

APPLICATION_ODP = (
    "application/vnd.oasis.opendocument.presentation"
)

# =============================================================================
# Images
# =============================================================================

IMAGE_PNG = "image/png"

IMAGE_JPEG = "image/jpeg"

IMAGE_GIF = "image/gif"

IMAGE_WEBP = "image/webp"

IMAGE_BMP = "image/bmp"

IMAGE_TIFF = "image/tiff"

IMAGE_SVG = "image/svg+xml"

IMAGE_ICO = "image/x-icon"

# =============================================================================
# Audio
# =============================================================================

AUDIO_MPEG = "audio/mpeg"

AUDIO_WAV = "audio/wav"

AUDIO_OGG = "audio/ogg"

AUDIO_AAC = "audio/aac"

# =============================================================================
# Video
# =============================================================================

VIDEO_MP4 = "video/mp4"

VIDEO_WEBM = "video/webm"

VIDEO_QUICKTIME = "video/quicktime"

VIDEO_X_MSVIDEO = "video/x-msvideo"

VIDEO_X_MATROSKA = "video/x-matroska"

# =============================================================================
# Archives
# =============================================================================

APPLICATION_RAR = (
    "application/vnd.rar"
)

APPLICATION_7Z = (
    "application/x-7z-compressed"
)

APPLICATION_TAR = (
    "application/x-tar"
)

# =============================================================================
# Fonts
# =============================================================================

FONT_WOFF = "font/woff"

FONT_WOFF2 = "font/woff2"

FONT_TTF = "font/ttf"

FONT_OTF = "font/otf"

# =============================================================================
# Charset
# =============================================================================

UTF8 = "utf-8"

ASCII = "ascii"

LATIN1 = "latin-1"

# =============================================================================
# Content Encoding
# =============================================================================

IDENTITY = "identity"

GZIP = "gzip"

DEFLATE = "deflate"

BR = "br"

# =============================================================================
# Default MIME Types
# =============================================================================

DEFAULT_RESPONSE = APPLICATION_JSON

DEFAULT_UPLOAD = APPLICATION_OCTET_STREAM

DEFAULT_DOWNLOAD = APPLICATION_OCTET_STREAM

DEFAULT_TEXT = TEXT_PLAIN

DEFAULT_IMAGE = IMAGE_PNG

# =============================================================================
# Supported Upload MIME Types
# =============================================================================

SUPPORTED_IMAGE_TYPES = (
    IMAGE_PNG,
    IMAGE_JPEG,
    IMAGE_GIF,
    IMAGE_WEBP,
    IMAGE_BMP,
    IMAGE_TIFF,
    IMAGE_SVG,
)

SUPPORTED_DOCUMENT_TYPES = (
    APPLICATION_PDF,
    APPLICATION_MSWORD,
    APPLICATION_DOCX,
    APPLICATION_XLS,
    APPLICATION_XLSX,
    APPLICATION_PPT,
    APPLICATION_PPTX,
    TEXT_PLAIN,
    TEXT_CSV,
)

SUPPORTED_ARCHIVE_TYPES = (
    APPLICATION_ZIP,
    APPLICATION_RAR,
    APPLICATION_7Z,
    APPLICATION_TAR,
    APPLICATION_GZIP,
)

SUPPORTED_AUDIO_TYPES = (
    AUDIO_MPEG,
    AUDIO_WAV,
    AUDIO_OGG,
    AUDIO_AAC,
)

SUPPORTED_VIDEO_TYPES = (
    VIDEO_MP4,
    VIDEO_WEBM,
    VIDEO_QUICKTIME,
    VIDEO_X_MSVIDEO,
    VIDEO_X_MATROSKA,
)

SUPPORTED_UPLOAD_TYPES = (
    SUPPORTED_IMAGE_TYPES
    + SUPPORTED_DOCUMENT_TYPES
    + SUPPORTED_ARCHIVE_TYPES
    + SUPPORTED_AUDIO_TYPES
    + SUPPORTED_VIDEO_TYPES
)