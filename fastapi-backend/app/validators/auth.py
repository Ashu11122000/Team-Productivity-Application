"""
Authentication validation utilities.

This module provides reusable validation helpers for authentication-
related workflows.

Responsibilities
----------------
- Registration validation
- Login validation
- Email verification validation
- Password reset validation
- Password confirmation validation
- Refresh token validation
- Token validation helpers

Validators remain framework-agnostic and raise ValueError.
"""

from __future__ import annotations

from app.validators.email import EmailValidator
from app.validators.password import PasswordValidator
from app.validators.username import UsernameValidator


class AuthValidator:
    """
    Collection of reusable authentication validators.
    """

    # ---------------------------------------------------------
    # Registration
    # ---------------------------------------------------------

    @classmethod
    def validate_registration(
        cls,
        *,
        username: str,
        email: str,
        password: str,
        confirm_password: str,
    ) -> dict[str, str]:
        """
        Validate user registration data.
        """

        username = UsernameValidator.validate_username(
            username
        )

        email = EmailValidator.validate_email(
            email
        )

        password = PasswordValidator.validate_confirmation(
            password,
            confirm_password,
        )

        password = PasswordValidator.validate_password(
            password,
            username=username,
            email=email,
        )

        return {
            "username": username,
            "email": email,
            "password": password,
        }

    # ---------------------------------------------------------
    # Login
    # ---------------------------------------------------------

    @classmethod
    def validate_login(
        cls,
        *,
        email: str,
        password: str,
    ) -> dict[str, str]:
        """
        Validate login payload.
        """

        email = EmailValidator.validate_email(
            email
        )

        password = PasswordValidator.validate_length(
            password
        )

        return {
            "email": email,
            "password": password,
        }

    # ---------------------------------------------------------
    # Email Verification
    # ---------------------------------------------------------

    @classmethod
    def validate_email_verification(
        cls,
        *,
        email: str,
        token: str,
    ) -> dict[str, str]:
        """
        Validate email verification request.
        """

        email = EmailValidator.validate_email(
            email
        )

        token = cls.validate_token(token)

        return {
            "email": email,
            "token": token,
        }

    # ---------------------------------------------------------
    # Forgot Password
    # ---------------------------------------------------------

    @classmethod
    def validate_forgot_password(
        cls,
        *,
        email: str,
    ) -> str:
        """
        Validate forgot-password request.
        """

        return EmailValidator.validate_email(email)

    # ---------------------------------------------------------
    # Reset Password
    # ---------------------------------------------------------

    @classmethod
    def validate_reset_password(
        cls,
        *,
        token: str,
        password: str,
        confirm_password: str,
    ) -> dict[str, str]:
        """
        Validate reset-password payload.
        """

        token = cls.validate_token(token)

        password = PasswordValidator.validate_confirmation(
            password,
            confirm_password,
        )

        password = PasswordValidator.validate_password(
            password
        )

        return {
            "token": token,
            "password": password,
        }

    # ---------------------------------------------------------
    # Change Password
    # ---------------------------------------------------------

    @classmethod
    def validate_change_password(
        cls,
        *,
        current_password: str,
        new_password: str,
        confirm_password: str,
        username: str | None = None,
        email: str | None = None,
    ) -> dict[str, str]:
        """
        Validate password change request.
        """

        current_password = PasswordValidator.validate_length(
            current_password
        )

        new_password = PasswordValidator.validate_confirmation(
            new_password,
            confirm_password,
        )

        new_password = PasswordValidator.validate_password(
            new_password,
            username=username,
            email=email,
        )

        if current_password == new_password:
            raise ValueError(
                "New password must be different from the current password."
            )

        return {
            "current_password": current_password,
            "new_password": new_password,
        }
        
            # ---------------------------------------------------------
    # Refresh Token
    # ---------------------------------------------------------

    @classmethod
    def validate_refresh_token(
        cls,
        token: str,
    ) -> str:
        """
        Validate refresh token.
        """

        return cls.validate_token(token)

    # ---------------------------------------------------------
    # Access Token
    # ---------------------------------------------------------

    @classmethod
    def validate_access_token(
        cls,
        token: str,
    ) -> str:
        """
        Validate access token.
        """

        return cls.validate_token(token)

    # ---------------------------------------------------------
    # Generic Token Validation
    # ---------------------------------------------------------

    @staticmethod
    def validate_token(
        token: str,
    ) -> str:
        """
        Validate authentication token.

        NOTE:
        This only validates the format.
        JWT signature, expiration and claims are validated
        inside app/core/security.py.
        """

        token = token.strip()

        if not token:
            raise ValueError(
                "Authentication token cannot be empty."
            )

        if len(token) < 32:
            raise ValueError(
                "Authentication token is invalid."
            )

        return token

    # ---------------------------------------------------------
    # Authorization Header
    # ---------------------------------------------------------

    @classmethod
    def validate_authorization_header(
        cls,
        authorization: str,
    ) -> str:
        """
        Validate Authorization header.

        Example:

            Authorization: Bearer <token>
        """

        authorization = authorization.strip()

        if not authorization:
            raise ValueError(
                "Authorization header is required."
            )

        if not authorization.startswith("Bearer "):
            raise ValueError(
                "Authorization header must use the Bearer scheme."
            )

        token = authorization[7:].strip()

        cls.validate_token(token)

        return authorization

    # ---------------------------------------------------------
    # Bearer Token Extraction
    # ---------------------------------------------------------

    @classmethod
    def extract_bearer_token(
        cls,
        authorization: str,
    ) -> str:
        """
        Extract Bearer token.
        """

        cls.validate_authorization_header(
            authorization
        )

        return authorization[7:].strip()

    # ---------------------------------------------------------
    # OTP Validation
    # ---------------------------------------------------------

    @staticmethod
    def validate_otp(
        otp: str,
        *,
        length: int = 6,
    ) -> str:
        """
        Validate one-time password.
        """

        otp = otp.strip()

        if not otp.isdigit():
            raise ValueError(
                "OTP must contain only digits."
            )

        if len(otp) != length:
            raise ValueError(
                f"OTP must contain exactly {length} digits."
            )

        return otp

    # ---------------------------------------------------------
    # MFA / TOTP Validation
    # ---------------------------------------------------------

    @classmethod
    def validate_totp_code(
        cls,
        code: str,
    ) -> str:
        """
        Validate TOTP code.
        """

        return cls.validate_otp(code)

    # ---------------------------------------------------------
    # Authentication Pair
    # ---------------------------------------------------------

    @classmethod
    def validate_credentials(
        cls,
        *,
        email: str,
        password: str,
    ) -> dict[str, str]:
        """
        Validate email/password pair.
        """

        email = EmailValidator.validate_email(email)

        password = PasswordValidator.validate_length(
            password
        )

        return {
            "email": email,
            "password": password,
        }

    # ---------------------------------------------------------
    # Utility
    # ---------------------------------------------------------

    @staticmethod
    def passwords_match(
        password: str,
        confirmation: str,
    ) -> bool:
        """
        Compare password and confirmation.
        """

        return password == confirmation

    @staticmethod
    def tokens_match(
        token_one: str,
        token_two: str,
    ) -> bool:
        """
        Compare authentication tokens.
        """

        return token_one == token_two

    @classmethod
    def is_valid_registration(
        cls,
        *,
        username: str,
        email: str,
        password: str,
        confirm_password: str,
    ) -> bool:
        """
        Validate registration without raising exceptions.
        """

        try:
            cls.validate_registration(
                username=username,
                email=email,
                password=password,
                confirm_password=confirm_password,
            )
            return True
        except ValueError:
            return False

    @classmethod
    def is_valid_login(
        cls,
        *,
        email: str,
        password: str,
    ) -> bool:
        """
        Validate login without raising exceptions.
        """

        try:
            cls.validate_login(
                email=email,
                password=password,
            )
            return True
        except ValueError:
            return False


__all__ = [
    "AuthValidator",
]