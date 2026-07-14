"""
Application validators.

This package provides reusable, framework-agnostic validation utilities used
throughout the Team Productivity Platform.

Validation responsibilities include:

- Authentication
- Users
- Notes
- Books
- Categories
- Tags
- Workspaces
- Teams
- Projects
- Comments
- Attachments
- Notifications
- Uploads
- Search
- Pagination

All validators raise ``ValueError`` and contain no business logic, database
queries, or framework-specific code.
"""

from app.validators.auth import AuthValidator
from app.validators.attachment import AttachmentValidator
from app.validators.base import BaseValidator
from app.validators.book import BookValidator
from app.validators.category import CategoryValidator
from app.validators.comment import CommentValidator
from app.validators.common import CommonValidator
from app.validators.email import EmailValidator
from app.validators.note import NoteValidator
from app.validators.notification import NotificationValidator
from app.validators.pagination import PaginationValidator
from app.validators.password import PasswordValidator
from app.validators.project import ProjectValidator
from app.validators.search import SearchValidator
from app.validators.tag import TagValidator
from app.validators.team import TeamValidator
from app.validators.upload import UploadValidator
from app.validators.username import UsernameValidator
from app.validators.workspace import WorkspaceValidator

__all__ = [
    "BaseValidator",
    "CommonValidator",
    "EmailValidator",
    "PasswordValidator",
    "UsernameValidator",
    "AuthValidator",
    "PaginationValidator",
    "SearchValidator",
    "NoteValidator",
    "BookValidator",
    "CategoryValidator",
    "TagValidator",
    "WorkspaceValidator",
    "TeamValidator",
    "ProjectValidator",
    "CommentValidator",
    "AttachmentValidator",
    "NotificationValidator",
    "UploadValidator",
]