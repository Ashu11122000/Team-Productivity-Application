"""
Username validation utilities.

This module provides reusable username validation helpers for the
Team Productivity Platform.

Responsibilities
----------------
- Username normalization
- Username format validation
- Username length validation
- Reserved username validation
- Allowed character validation
- Username policy enforcement

Validators are framework-agnostic and raise ValueError.
"""

from __future__ import annotations

import re
from typing import Iterable

from app.validators.common import CommonValidator


class UsernameValidator(CommonValidator):
    """
    Collection of reusable username validation helpers.
    """

    DEFAULT_MIN_LENGTH = 3
    DEFAULT_MAX_LENGTH = 30

    USERNAME_PATTERN = (
        r"^[a-zA-Z0-9](?:[a-zA-Z0-9._-]*[a-zA-Z0-9])?$"
    )

    RESERVED_USERNAMES = {
        "admin",
        "administrator",
        "root",
        "system",
        "support",
        "help",
        "contact",
        "owner",
        "moderator",
        "staff",
        "guest",
        "api",
        "auth",
        "login",
        "logout",
        "signup",
        "register",
        "settings",
        "profile",
        "dashboard",
        "user",
        "users",
        "workspace",
        "team",
        "project",
        "projects",
        "note",
        "notes",
        "notification",
        "notifications",
    }

    # ---------------------------------------------------------
    # Normalization
    # ---------------------------------------------------------

    @classmethod
    def normalize_username(
        cls,
        username: str,
    ) -> str:
        """
        Normalize username.
        """

        username = cls.ensure_not_blank(
            username,
            field_name="Username",
        )

        return username.strip().lower()

    # ---------------------------------------------------------
    # Length Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_length(
        cls,
        username: str,
    ) -> str:
        """
        Validate username length.
        """

        username = cls.normalize_username(username)

        return super().validate_length(
            username,
            field_name="Username",
            min_length=cls.DEFAULT_MIN_LENGTH,
            max_length=cls.DEFAULT_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Format Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_format(
        cls,
        username: str,
    ) -> str:
        """
        Validate username format.
        """

        username = cls.validate_length(username)

        cls.validate_regex(
            username,
            pattern=cls.USERNAME_PATTERN,
            field_name="Username",
        )

        return username

    # ---------------------------------------------------------
    # Consecutive Symbols
    # ---------------------------------------------------------

    @classmethod
    def validate_consecutive_symbols(
        cls,
        username: str,
    ) -> str:
        """
        Prevent consecutive separators.
        """

        username = cls.validate_format(username)

        invalid = (
            "..",
            "__",
            "--",
            "._",
            "_.",
            ".-",
            "-.",
            "_-",
            "-_",
        )

        if any(item in username for item in invalid):
            raise ValueError(
                "Username contains consecutive symbols."
            )

        return username

    # ---------------------------------------------------------
    # Reserved Username
    # ---------------------------------------------------------

    @classmethod
    def validate_reserved(
        cls,
        username: str,
    ) -> str:
        """
        Prevent reserved usernames.
        """

        username = cls.validate_consecutive_symbols(
            username
        )

        if username in cls.RESERVED_USERNAMES:
            raise ValueError(
                "Username is reserved."
            )

        return username

    # ---------------------------------------------------------
    # Numeric Username
    # ---------------------------------------------------------

    @classmethod
    def validate_not_numeric(
        cls,
        username: str,
    ) -> str:
        """
        Prevent numeric-only usernames.
        """

        username = cls.validate_reserved(
            username
        )

        if username.isdigit():
            raise ValueError(
                "Username cannot contain only numbers."
            )

        return username
    
        # ---------------------------------------------------------
    # Repeated Character Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_repeated_characters(
        cls,
        username: str,
        *,
        max_repeated: int = 3,
    ) -> str:
        """
        Prevent excessive repeated characters.

        Example:
            johnnnn
            aaaaa
        """

        username = cls.validate_not_numeric(username)

        count = 1

        for index in range(1, len(username)):
            if username[index] == username[index - 1]:
                count += 1

                if count > max_repeated:
                    raise ValueError(
                        "Username contains too many repeated characters."
                    )
            else:
                count = 1

        return username

    # ---------------------------------------------------------
    # Prefix / Suffix Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_prefix_suffix(
        cls,
        username: str,
    ) -> str:
        """
        Ensure username does not start or end with
        '.', '_' or '-'.
        """

        username = cls.validate_repeated_characters(
            username
        )

        if username.startswith((".", "_", "-")):
            raise ValueError(
                "Username cannot start with '.', '_' or '-'."
            )

        if username.endswith((".", "_", "-")):
            raise ValueError(
                "Username cannot end with '.', '_' or '-'."
            )

        return username

    # ---------------------------------------------------------
    # Whitespace Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_whitespace(
        cls,
        username: str,
    ) -> str:
        """
        Ensure username contains no whitespace.
        """

        username = cls.validate_prefix_suffix(
            username
        )

        if any(char.isspace() for char in username):
            raise ValueError(
                "Username cannot contain whitespace."
            )

        return username

    # ---------------------------------------------------------
    # Similarity Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_not_equal(
        cls,
        username: str,
        other: str,
        *,
        field_name: str = "Value",
    ) -> str:
        """
        Ensure username differs from another value.
        """

        username = cls.validate_whitespace(username)

        if username.lower() == other.lower():
            raise ValueError(
                f"Username cannot be the same as {field_name.lower()}."
            )

        return username

    # ---------------------------------------------------------
    # Username Collection
    # ---------------------------------------------------------

    @classmethod
    def validate_username_list(
        cls,
        usernames: Iterable[str],
        *,
        min_items: int = 1,
        max_items: int = 100,
    ) -> list[str]:
        """
        Validate a collection of usernames.
        """

        items = [
            cls.validate_username(username)
            for username in usernames
        ]

        cls.validate_collection(
            items,
            field_name="Usernames",
            min_items=min_items,
            max_items=max_items,
        )

        cls.ensure_unique(
            items,
            field_name="Usernames",
        )

        return items

    # ---------------------------------------------------------
    # Username Masking
    # ---------------------------------------------------------

    @classmethod
    def mask_username(
        cls,
        username: str,
    ) -> str:
        """
        Mask username.

        Example:
            ashish123

        becomes

            as******3
        """

        username = cls.validate_username(username)

        if len(username) <= 2:
            return "*" * len(username)

        return (
            username[:2]
            + "*" * (len(username) - 3)
            + username[-1]
        )

    # ---------------------------------------------------------
    # Username Availability Helper
    # ---------------------------------------------------------

    @classmethod
    def normalize_for_lookup(
        cls,
        username: str,
    ) -> str:
        """
        Normalize username before database lookup.
        """

        return cls.normalize_username(username)

    # ---------------------------------------------------------
    # Complete Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_username(
        cls,
        username: str,
    ) -> str:
        """
        Perform complete username validation.
        """

        return cls.validate_whitespace(username)

    # ---------------------------------------------------------
    # Utility
    # ---------------------------------------------------------

    @classmethod
    def is_valid(
        cls,
        username: str,
    ) -> bool:
        """
        Check whether a username satisfies the policy.
        """

        try:
            cls.validate_username(username)
            return True
        except ValueError:
            return False


__all__ = [
    "UsernameValidator",
]