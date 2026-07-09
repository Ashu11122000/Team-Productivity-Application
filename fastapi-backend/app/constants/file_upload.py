"""
File upload and storage constants.

This module defines reusable constants for file uploads, storage,
validation, processing, and metadata.

Environment-specific configuration such as UPLOAD_DIRECTORY,
MAX_UPLOAD_SIZE, STORAGE_DRIVER, MINIO_ENDPOINT, etc.
is loaded from app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Storage Providers
# =============================================================================

LOCAL_STORAGE = "local"

MINIO_STORAGE = "minio"

AWS_S3_STORAGE = "s3"

# =============================================================================
# Upload Categories
# =============================================================================

IMAGE = "image"

DOCUMENT = "document"

ARCHIVE = "archive"

VIDEO = "video"

AUDIO = "audio"

OTHER = "other"

# =============================================================================
# Image Extensions
# =============================================================================

PNG = ".png"

JPG = ".jpg"

JPEG = ".jpeg"

GIF = ".gif"

BMP = ".bmp"

WEBP = ".webp"

SVG = ".svg"

ICO = ".ico"

TIFF = ".tiff"

IMAGE_EXTENSIONS = (
    PNG,
    JPG,
    JPEG,
    GIF,
    BMP,
    WEBP,
    SVG,
    ICO,
    TIFF,
)

# =============================================================================
# Document Extensions
# =============================================================================

PDF = ".pdf"

DOC = ".doc"

DOCX = ".docx"

TXT = ".txt"

RTF = ".rtf"

ODT = ".odt"

XLS = ".xls"

XLSX = ".xlsx"

CSV = ".csv"

PPT = ".ppt"

PPTX = ".pptx"

DOCUMENT_EXTENSIONS = (
    PDF,
    DOC,
    DOCX,
    TXT,
    RTF,
    ODT,
    XLS,
    XLSX,
    CSV,
    PPT,
    PPTX,
)

# =============================================================================
# Archive Extensions
# =============================================================================

ZIP = ".zip"

RAR = ".rar"

TAR = ".tar"

GZ = ".gz"

SEVEN_Z = ".7z"

ARCHIVE_EXTENSIONS = (
    ZIP,
    RAR,
    TAR,
    GZ,
    SEVEN_Z,
)

# =============================================================================
# Audio Extensions
# =============================================================================

MP3 = ".mp3"

WAV = ".wav"

AAC = ".aac"

OGG = ".ogg"

AUDIO_EXTENSIONS = (
    MP3,
    WAV,
    AAC,
    OGG,
)

# =============================================================================
# Video Extensions
# =============================================================================

MP4 = ".mp4"

AVI = ".avi"

MKV = ".mkv"

MOV = ".mov"

WEBM = ".webm"

VIDEO_EXTENSIONS = (
    MP4,
    AVI,
    MKV,
    MOV,
    WEBM,
)

# =============================================================================
# Combined Supported Extensions
# =============================================================================

SUPPORTED_EXTENSIONS = (
    IMAGE_EXTENSIONS
    + DOCUMENT_EXTENSIONS
    + ARCHIVE_EXTENSIONS
    + AUDIO_EXTENSIONS
    + VIDEO_EXTENSIONS
)

# =============================================================================
# Upload Status
# =============================================================================

PENDING = "pending"

UPLOADING = "uploading"

UPLOADED = "uploaded"

PROCESSING = "processing"

COMPLETED = "completed"

FAILED = "failed"

DELETED = "deleted"

# =============================================================================
# File Visibility
# =============================================================================

PUBLIC = "public"

PRIVATE = "private"

PROTECTED = "protected"

# =============================================================================
# Image Processing
# =============================================================================

ORIGINAL = "original"

THUMBNAIL = "thumbnail"

MEDIUM = "medium"

LARGE = "large"

# =============================================================================
# Thumbnail Sizes
# =============================================================================

THUMBNAIL_SIZE = (150, 150)

MEDIUM_SIZE = (600, 600)

LARGE_SIZE = (1200, 1200)

# =============================================================================
# File Metadata Keys
# =============================================================================

FILE_ID = "file_id"

FILE_NAME = "file_name"

ORIGINAL_NAME = "original_name"

FILE_EXTENSION = "extension"

FILE_SIZE = "size"

CONTENT_TYPE = "content_type"

FILE_PATH = "path"

FILE_URL = "url"

CHECKSUM = "checksum"

OWNER_ID = "owner_id"

CREATED_AT = "created_at"

UPDATED_AT = "updated_at"

# =============================================================================
# Compression
# =============================================================================

NO_COMPRESSION = "none"

ZIP_COMPRESSION = "zip"

GZIP_COMPRESSION = "gzip"

# =============================================================================
# Checksum Algorithms
# =============================================================================

MD5 = "md5"

SHA1 = "sha1"

SHA256 = "sha256"

# =============================================================================
# Virus Scan Status (Future)
# =============================================================================

SCAN_PENDING = "pending"

SCAN_RUNNING = "running"

SCAN_CLEAN = "clean"

SCAN_INFECTED = "infected"

SCAN_FAILED = "failed"

# =============================================================================
# File Actions
# =============================================================================

UPLOAD = "upload"

DOWNLOAD = "download"

DELETE = "delete"

RESTORE = "restore"

COPY = "copy"

MOVE = "move"

RENAME = "rename"

# =============================================================================
# Upload Sources
# =============================================================================

WEB = "web"

MOBILE = "mobile"

API = "api"

# =============================================================================
# Temporary Uploads
# =============================================================================

TEMP_DIRECTORY = "temp"

CHUNK_DIRECTORY = "chunks"

# =============================================================================
# Chunk Upload (Future)
# =============================================================================

DEFAULT_CHUNK_SIZE = 5 * 1024 * 1024  # 5 MB

MAX_CHUNKS = 1000