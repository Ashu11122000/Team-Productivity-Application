"""
Email validation utilities.

This module provides reusable email validation helpers for the Team
Productivity Platform.

Responsibilities
----------------
- Email normalization
- Email format validation
- Disposable email detection
- Allowed domain validation
- Blocked domain validation
- Local-part validation
- Domain validation
- Email length validation

The validators are framework-agnostic and raise ValueError so they can
be reused across:

- Pydantic Schemas
- Services
- Repositories
- API Routes
- Background Tasks
"""

from __future__ import annotations

import re
from typing import Iterable

from app.validators.common import CommonValidator


class EmailValidator(CommonValidator):
    """
    Collection of reusable email validation helpers.
    """

    EMAIL_PATTERN = (
        r"^(?=.{1,254}$)"
        r"(?=.{1,64}@)"
        r"[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+"
        r"(?:\.[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+)*"
        r"@"
        r"(?:[A-Za-z0-9]"
        r"(?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+"
        r"[A-Za-z]{2,}$"
    )

    # ---------------------------------------------------------
    # Normalization
    # ---------------------------------------------------------

    @classmethod
    def normalize_email(
        cls,
        email: str,
    ) -> str:
        """
        Normalize email.

        Example:

        USER@Example.COM
            ->
        user@example.com
        """

        email = cls.ensure_not_blank(
            email,
            field_name="Email",
        )

        return email.strip().lower()

    # ---------------------------------------------------------
    # Basic Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_email(
        cls,
        email: str,
    ) -> str:
        """
        Validate email format.
        """

        email = cls.normalize_email(email)

        if len(email) > 254:
            raise ValueError(
                "Email address exceeds "
                "maximum allowed length."
            )

        cls.validate_regex(
            email,
            pattern=cls.EMAIL_PATTERN,
            field_name="Email",
        )

        return email

    # ---------------------------------------------------------
    # Local Part Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_local_part(
        cls,
        email: str,
    ) -> str:
        """
        Validate local part of email.
        """

        email = cls.validate_email(email)

        local_part = email.split("@", 1)[0]

        if len(local_part) > 64:
            raise ValueError(
                "Email username is too long."
            )

        if local_part.startswith("."):
            raise ValueError(
                "Email username cannot start "
                "with a period."
            )

        if local_part.endswith("."):
            raise ValueError(
                "Email username cannot end "
                "with a period."
            )

        if ".." in local_part:
            raise ValueError(
                "Email username contains "
                "consecutive periods."
            )

        return email

    # ---------------------------------------------------------
    # Domain Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_domain(
        cls,
        email: str,
    ) -> str:
        """
        Validate email domain.
        """

        email = cls.validate_local_part(email)

        domain = email.split("@", 1)[1]

        if domain.startswith("-"):
            raise ValueError(
                "Invalid email domain."
            )

        if domain.endswith("-"):
            raise ValueError(
                "Invalid email domain."
            )

        if ".." in domain:
            raise ValueError(
                "Invalid email domain."
            )

        return email

    # ---------------------------------------------------------
    # Allowed Domains
    # ---------------------------------------------------------

    @classmethod
    def validate_allowed_domains(
        cls,
        email: str,
        *,
        allowed_domains: Iterable[str],
    ) -> str:
        """
        Ensure email belongs to an allowed domain.
        """

        email = cls.validate_domain(email)

        domain = email.rsplit("@", 1)[1]

        allowed = {
            item.lower()
            for item in allowed_domains
        }

        if domain not in allowed:
            raise ValueError(
                "Email domain is not allowed."
            )

        return email
    
        # ---------------------------------------------------------
    # Blocked Domains
    # ---------------------------------------------------------

    @classmethod
    def validate_blocked_domains(
        cls,
        email: str,
        *,
        blocked_domains: Iterable[str],
    ) -> str:
        """
        Ensure email does not belong to a blocked domain.
        """

        email = cls.validate_domain(email)

        domain = email.rsplit("@", 1)[1]

        blocked = {
            item.lower()
            for item in blocked_domains
        }

        if domain in blocked:
            raise ValueError(
                "Email domain is not permitted."
            )

        return email

    # ---------------------------------------------------------
    # Disposable Email Detection
    # ---------------------------------------------------------

    @classmethod
    def validate_non_disposable(
        cls,
        email: str,
        *,
        disposable_domains: Iterable[str],
    ) -> str:
        """
        Reject disposable email providers.
        """

        email = cls.validate_domain(email)

        domain = email.rsplit("@", 1)[1]

        disposable = {
            item.lower()
            for item in disposable_domains
        }

        if domain in disposable:
            raise ValueError(
                "Disposable email addresses are not allowed."
            )

        return email

    # ---------------------------------------------------------
    # Corporate Email
    # ---------------------------------------------------------

    @classmethod
    def validate_corporate_email(
        cls,
        email: str,
        *,
        public_domains: Iterable[str],
    ) -> str:
        """
        Validate corporate email.

        Rejects common public providers.
        """

        email = cls.validate_domain(email)

        domain = email.rsplit("@", 1)[1]

        public = {
            item.lower()
            for item in public_domains
        }

        if domain in public:
            raise ValueError(
                "Please use your organization email address."
            )

        return email

    # ---------------------------------------------------------
    # Multiple Emails
    # ---------------------------------------------------------

    @classmethod
    def validate_email_list(
        cls,
        emails: Iterable[str],
        *,
        min_items: int = 1,
        max_items: int = 50,
    ) -> list[str]:
        """
        Validate list of email addresses.
        """

        result = [
            cls.validate_email(email)
            for email in emails
        ]

        cls.validate_collection(
            result,
            field_name="Emails",
            min_items=min_items,
            max_items=max_items,
        )

        cls.ensure_unique(
            result,
            field_name="Emails",
        )

        return result

    # ---------------------------------------------------------
    # Email Masking
    # ---------------------------------------------------------

    @staticmethod
    def mask_email(
        email: str,
    ) -> str:
        """
        Mask email address.

        Example
        -------
        john.doe@example.com

        becomes

        jo******@example.com
        """

        email = EmailValidator.validate_email(email)

        local, domain = email.split("@", 1)

        if len(local) <= 2:
            masked = "*" * len(local)
        else:
            masked = (
                local[:2]
                + "*" * (len(local) - 2)
            )

        return f"{masked}@{domain}"

    # ---------------------------------------------------------
    # Email Comparison
    # ---------------------------------------------------------

    @classmethod
    def emails_match(
        cls,
        first: str,
        second: str,
    ) -> bool:
        """
        Compare two email addresses after normalization.
        """

        return (
            cls.normalize_email(first)
            == cls.normalize_email(second)
        )

    # ---------------------------------------------------------
    # Email Username
    # ---------------------------------------------------------

    @classmethod
    def extract_username(
        cls,
        email: str,
    ) -> str:
        """
        Extract username from email.
        """

        email = cls.validate_email(email)

        return email.split("@", 1)[0]

    # ---------------------------------------------------------
    # Email Domain Extraction
    # ---------------------------------------------------------

    @classmethod
    def extract_domain(
        cls,
        email: str,
    ) -> str:
        """
        Extract domain from email.
        """

        email = cls.validate_email(email)

        return email.split("@", 1)[1]

    # ---------------------------------------------------------
    # Utility
    # ---------------------------------------------------------

    @classmethod
    def is_valid(
        cls,
        email: str,
    ) -> bool:
        """
        Check whether an email is valid without raising exceptions.
        """

        try:
            cls.validate_email(email)
            return True
        except ValueError:
            return False


__all__ = [
    "EmailValidator",
]