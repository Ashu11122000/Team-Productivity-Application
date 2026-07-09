"""
Email-related constants.

This module centralizes reusable email constants used throughout
the Team Productivity Platform.

SMTP configuration, sender information, and credentials are loaded
from app.core.config.settings.
"""

from __future__ import annotations

# =============================================================================
# Email Providers
# =============================================================================

SMTP_PROVIDER = "smtp"

SENDGRID_PROVIDER = "sendgrid"

MAILGUN_PROVIDER = "mailgun"

AMAZON_SES_PROVIDER = "amazon_ses"

# =============================================================================
# Email Types
# =============================================================================

WELCOME_EMAIL = "welcome"

EMAIL_VERIFICATION = "email_verification"

PASSWORD_RESET = "password_reset"

PASSWORD_CHANGED = "password_changed"

LOGIN_NOTIFICATION = "login_notification"

ACCOUNT_LOCKED = "account_locked"

ACCOUNT_DELETED = "account_deleted"

INVITATION = "invitation"

GENERAL_NOTIFICATION = "general_notification"

# =============================================================================
# Email Priorities
# =============================================================================

LOW_PRIORITY = "low"

NORMAL_PRIORITY = "normal"

HIGH_PRIORITY = "high"

CRITICAL_PRIORITY = "critical"

# =============================================================================
# Email Status
# =============================================================================

STATUS_PENDING = "pending"

STATUS_QUEUED = "queued"

STATUS_SENDING = "sending"

STATUS_SENT = "sent"

STATUS_DELIVERED = "delivered"

STATUS_FAILED = "failed"

STATUS_BOUNCED = "bounced"

STATUS_OPENED = "opened"

STATUS_CLICKED = "clicked"

# =============================================================================
# Email Templates
# =============================================================================

WELCOME_TEMPLATE = "welcome.html"

EMAIL_VERIFICATION_TEMPLATE = "email_verification.html"

PASSWORD_RESET_TEMPLATE = "password_reset.html"

PASSWORD_CHANGED_TEMPLATE = "password_changed.html"

LOGIN_NOTIFICATION_TEMPLATE = "login_notification.html"

INVITATION_TEMPLATE = "invitation.html"

GENERIC_TEMPLATE = "generic.html"

# =============================================================================
# Email Subjects
# =============================================================================

WELCOME_SUBJECT = "Welcome to Team Productivity Platform"

VERIFY_EMAIL_SUBJECT = "Verify Your Email Address"

PASSWORD_RESET_SUBJECT = "Reset Your Password"

PASSWORD_CHANGED_SUBJECT = "Your Password Has Been Changed"

LOGIN_NOTIFICATION_SUBJECT = "New Login Detected"

ACCOUNT_LOCKED_SUBJECT = "Your Account Has Been Locked"

INVITATION_SUBJECT = "You're Invited to Join Team Productivity Platform"

# =============================================================================
# MIME Types
# =============================================================================

TEXT_PLAIN = "text/plain"

TEXT_HTML = "text/html"

MULTIPART_ALTERNATIVE = "multipart/alternative"

MULTIPART_MIXED = "multipart/mixed"

# =============================================================================
# Charset
# =============================================================================

DEFAULT_CHARSET = "utf-8"

# =============================================================================
# Header Names
# =============================================================================

HEADER_FROM = "From"

HEADER_TO = "To"

HEADER_CC = "Cc"

HEADER_BCC = "Bcc"

HEADER_REPLY_TO = "Reply-To"

HEADER_SUBJECT = "Subject"

HEADER_CONTENT_TYPE = "Content-Type"

HEADER_MESSAGE_ID = "Message-ID"

# =============================================================================
# Attachment Types
# =============================================================================

ATTACHMENT_PDF = "pdf"

ATTACHMENT_IMAGE = "image"

ATTACHMENT_DOCUMENT = "document"

ATTACHMENT_SPREADSHEET = "spreadsheet"

# =============================================================================
# Attachment MIME Types
# =============================================================================

PDF_MIME = "application/pdf"

PNG_MIME = "image/png"

JPEG_MIME = "image/jpeg"

SVG_MIME = "image/svg+xml"

DOCX_MIME = (
    "application/vnd.openxmlformats-officedocument."
    "wordprocessingml.document"
)

XLSX_MIME = (
    "application/vnd.openxmlformats-officedocument."
    "spreadsheetml.sheet"
)

# =============================================================================
# Email Verification
# =============================================================================

VERIFICATION_PENDING = "pending"

VERIFICATION_COMPLETED = "completed"

VERIFICATION_EXPIRED = "expired"

VERIFICATION_FAILED = "failed"

# =============================================================================
# Password Reset
# =============================================================================

RESET_PENDING = "pending"

RESET_COMPLETED = "completed"

RESET_EXPIRED = "expired"

RESET_FAILED = "failed"

# =============================================================================
# Placeholder Variables
# =============================================================================

PLACEHOLDER_NAME = "{{ name }}"

PLACEHOLDER_EMAIL = "{{ email }}"

PLACEHOLDER_USERNAME = "{{ username }}"

PLACEHOLDER_VERIFICATION_URL = "{{ verification_url }}"

PLACEHOLDER_RESET_URL = "{{ reset_url }}"

PLACEHOLDER_LOGIN_TIME = "{{ login_time }}"

PLACEHOLDER_DEVICE = "{{ device }}"

PLACEHOLDER_IP_ADDRESS = "{{ ip_address }}"

PLACEHOLDER_SUPPORT_EMAIL = "{{ support_email }}"

PLACEHOLDER_APP_NAME = "{{ app_name }}"

# =============================================================================
# Retry Configuration
# =============================================================================

DEFAULT_RETRY_COUNT = 3

DEFAULT_RETRY_DELAY_SECONDS = 60

# =============================================================================
# Email Queue
# =============================================================================

EMAIL_QUEUE = "email"

# =============================================================================
# File Extensions
# =============================================================================

HTML_EXTENSION = ".html"

TXT_EXTENSION = ".txt"

# =============================================================================
# Template Directory
# =============================================================================

EMAIL_TEMPLATE_DIRECTORY = "email"

# =============================================================================
# Common Metadata Keys
# =============================================================================

MESSAGE_ID = "message_id"

EMAIL_ID = "email_id"

RECIPIENT = "recipient"

SENDER = "sender"

SUBJECT = "subject"

BODY = "body"

TEMPLATE = "template"

ATTACHMENTS = "attachments"

STATUS = "status"

PRIORITY = "priority"

CREATED_AT = "created_at"

SENT_AT = "sent_at"