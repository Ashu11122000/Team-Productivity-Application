"""
Password validation utilities.

This module provides reusable password validation helpers for the
Team Productivity Platform.

Responsibilities
----------------
- Password strength validation
- Password length validation
- Uppercase validation
- Lowercase validation
- Numeric validation
- Special character validation
- Whitespace validation
- Password confirmation
- Password policy enforcement

All validators raise ValueError and remain framework-agnostic.
"""

from __future__ import annotations

import re

from app.validators.common import CommonValidator


class PasswordValidator(CommonValidator):
    """
    Reusable password validation helpers.
    """

    DEFAULT_MIN_LENGTH = 8
    DEFAULT_MAX_LENGTH = 128

    UPPERCASE_PATTERN = r"[A-Z]"
    LOWERCASE_PATTERN = r"[a-z]"
    DIGIT_PATTERN = r"\d"
    SPECIAL_CHARACTER_PATTERN = (
        r"[!@#$%^&*()_\-+=\[\]{}|\\:;\"'<>,.?/~`]"
    )

    # ---------------------------------------------------------
    # Length Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_length(
        cls,
        password: str,
    ) -> str:
        """
        Validate password length.
        """

        return super().validate_length(
            password,
            field_name="Password",
            min_length=cls.DEFAULT_MIN_LENGTH,
            max_length=cls.DEFAULT_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Uppercase Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_uppercase(
        cls,
        password: str,
    ) -> str:
        """
        Ensure password contains an uppercase letter.
        """

        password = cls.validate_length(password)

        if re.search(cls.UPPERCASE_PATTERN, password) is None:
            raise ValueError(
                "Password must contain at least one uppercase letter."
            )

        return password

    # ---------------------------------------------------------
    # Lowercase Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_lowercase(
        cls,
        password: str,
    ) -> str:
        """
        Ensure password contains a lowercase letter.
        """

        password = cls.validate_uppercase(password)

        if re.search(cls.LOWERCASE_PATTERN, password) is None:
            raise ValueError(
                "Password must contain at least one lowercase letter."
            )

        return password

    # ---------------------------------------------------------
    # Numeric Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_digit(
        cls,
        password: str,
    ) -> str:
        """
        Ensure password contains a digit.
        """

        password = cls.validate_lowercase(password)

        if re.search(cls.DIGIT_PATTERN, password) is None:
            raise ValueError(
                "Password must contain at least one numeric digit."
            )

        return password

    # ---------------------------------------------------------
    # Special Character Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_special_character(
        cls,
        password: str,
    ) -> str:
        """
        Ensure password contains a special character.
        """

        password = cls.validate_digit(password)

        if re.search(
            cls.SPECIAL_CHARACTER_PATTERN,
            password,
        ) is None:
            raise ValueError(
                "Password must contain at least one special character."
            )

        return password

    # ---------------------------------------------------------
    # Whitespace Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_whitespace(
        cls,
        password: str,
    ) -> str:
        """
        Ensure password contains no whitespace.
        """

        password = cls.validate_special_character(password)

        if any(character.isspace() for character in password):
            raise ValueError(
                "Password cannot contain whitespace."
            )

        return password

    # ---------------------------------------------------------
    # Password Confirmation
    # ---------------------------------------------------------

    @classmethod
    def validate_confirmation(
        cls,
        password: str,
        confirmation: str,
    ) -> str:
        """
        Validate password confirmation.
        """

        password = cls.validate_whitespace(password)

        if password != confirmation:
            raise ValueError(
                "Passwords do not match."
            )

        return password
    
        # ---------------------------------------------------------
    # Sequential Character Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_no_sequential_characters(
        cls,
        password: str,
        *,
        sequence_length: int = 4,
    ) -> str:
        """
        Prevent sequential characters.

        Examples:
            1234
            abcd
            ABCD
        """

        password = cls.validate_whitespace(password)

        password_lower = password.lower()

        for index in range(
            len(password_lower) - sequence_length + 1
        ):
            chunk = password_lower[
                index : index + sequence_length
            ]

            if chunk.isalpha():
                if all(
                    ord(chunk[i]) + 1 == ord(chunk[i + 1])
                    for i in range(len(chunk) - 1)
                ):
                    raise ValueError(
                        "Password cannot contain sequential letters."
                    )

            if chunk.isdigit():
                if all(
                    ord(chunk[i]) + 1 == ord(chunk[i + 1])
                    for i in range(len(chunk) - 1)
                ):
                    raise ValueError(
                        "Password cannot contain sequential numbers."
                    )

        return password

    # ---------------------------------------------------------
    # Repeated Character Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_no_repeated_characters(
        cls,
        password: str,
        *,
        max_repeated: int = 3,
    ) -> str:
        """
        Prevent excessive repeated characters.
        """

        password = cls.validate_no_sequential_characters(
            password
        )

        count = 1

        for index in range(1, len(password)):
            if password[index] == password[index - 1]:
                count += 1

                if count > max_repeated:
                    raise ValueError(
                        "Password contains too many repeated characters."
                    )
            else:
                count = 1

        return password

    # ---------------------------------------------------------
    # Common Password Validation
    # ---------------------------------------------------------

    COMMON_PASSWORDS = {
        "password",
        "password123",
        "admin",
        "admin123",
        "qwerty",
        "qwerty123",
        "welcome",
        "letmein",
        "123456",
        "12345678",
        "123456789",
        "111111",
        "000000",
    }

    @classmethod
    def validate_common_password(
        cls,
        password: str,
    ) -> str:
        """
        Reject common passwords.
        """

        password = cls.validate_no_repeated_characters(
            password
        )

        if password.lower() in cls.COMMON_PASSWORDS:
            raise ValueError(
                "Password is too common."
            )

        return password

    # ---------------------------------------------------------
    # Username Similarity
    # ---------------------------------------------------------

    @classmethod
    def validate_not_similar_to_username(
        cls,
        password: str,
        username: str,
    ) -> str:
        """
        Ensure password is different from username.
        """

        password = cls.validate_common_password(
            password
        )

        if username.lower() in password.lower():
            raise ValueError(
                "Password must not contain the username."
            )

        return password

    # ---------------------------------------------------------
    # Email Similarity
    # ---------------------------------------------------------

    @classmethod
    def validate_not_similar_to_email(
        cls,
        password: str,
        email: str,
    ) -> str:
        """
        Ensure password is different from email.
        """

        local_part = email.split("@", 1)[0].lower()

        if local_part and local_part in password.lower():
            raise ValueError(
                "Password must not contain your email."
            )

        return password

    # ---------------------------------------------------------
    # Password Strength
    # ---------------------------------------------------------

    @classmethod
    def calculate_strength(
        cls,
        password: str,
    ) -> int:
        """
        Calculate password strength score.

        Maximum score: 6
        """

        score = 0

        if len(password) >= 8:
            score += 1

        if len(password) >= 12:
            score += 1

        if re.search(cls.UPPERCASE_PATTERN, password):
            score += 1

        if re.search(cls.LOWERCASE_PATTERN, password):
            score += 1

        if re.search(cls.DIGIT_PATTERN, password):
            score += 1

        if re.search(
            cls.SPECIAL_CHARACTER_PATTERN,
            password,
        ):
            score += 1

        return score

    # ---------------------------------------------------------
    # Complete Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_password(
        cls,
        password: str,
        *,
        username: str | None = None,
        email: str | None = None,
    ) -> str:
        """
        Perform complete password validation.
        """

        password = cls.validate_common_password(
            password
        )

        if username:
            password = cls.validate_not_similar_to_username(
                password,
                username,
            )

        if email:
            password = cls.validate_not_similar_to_email(
                password,
                email,
            )

        return password

    # ---------------------------------------------------------
    # Utility
    # ---------------------------------------------------------

    @classmethod
    def is_strong_password(
        cls,
        password: str,
    ) -> bool:
        """
        Check whether password satisfies the complete policy.
        """

        try:
            cls.validate_password(password)
            return True
        except ValueError:
            return False


__all__ = [
    "PasswordValidator",
]