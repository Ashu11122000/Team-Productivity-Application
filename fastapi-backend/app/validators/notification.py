"""
Notification validation utilities.

This module contains validation helpers for notification-related operations.

Responsibilities
----------------
- Notification title validation
- Message validation
- URL validation
- UUID validation
- Recipient validation
- Notification type validation
- Notification status validation
- Priority validation
- Search validation

Validators remain framework-agnostic and raise only ValueError.
"""

from __future__ import annotations

from enum import Enum
from typing import Any
from typing import Iterable
from uuid import UUID

from app.validators.common import CommonValidator


class NotificationValidator(CommonValidator):
    """
    Validator for notification-related data.
    """

    DEFAULT_TITLE_MIN_LENGTH = 2
    DEFAULT_TITLE_MAX_LENGTH = 200

    DEFAULT_MESSAGE_MAX_LENGTH = 5000

    DEFAULT_MAX_RECIPIENTS = 1000

    DEFAULT_MAX_KEYWORDS = 50

    # ---------------------------------------------------------
    # Title
    # ---------------------------------------------------------

    @classmethod
    def validate_title(
        cls,
        value: str,
    ) -> str:
        """
        Validate notification title.
        """

        return super().validate_title(
            value,
            field_name="Notification title",
            min_length=cls.DEFAULT_TITLE_MIN_LENGTH,
            max_length=cls.DEFAULT_TITLE_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # Message
    # ---------------------------------------------------------

    @classmethod
    def validate_message(
        cls,
        value: str,
    ) -> str:
        """
        Validate notification message.
        """

        return super().validate_description(
            value,
            field_name="Notification message",
            max_length=cls.DEFAULT_MESSAGE_MAX_LENGTH,
        )

    # ---------------------------------------------------------
    # URL
    # ---------------------------------------------------------

    @classmethod
    def validate_action_url(
        cls,
        value: str,
    ) -> str:
        """
        Validate notification action URL.
        """

        return cls.validate_url(
            value,
            field_name="Notification action URL",
        )

    # ---------------------------------------------------------
    # UUID Validators
    # ---------------------------------------------------------

    @classmethod
    def validate_notification_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate notification UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Notification ID",
        )

    @classmethod
    def validate_sender_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate sender UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Sender ID",
        )

    @classmethod
    def validate_recipient_id(
        cls,
        value: UUID | str,
    ) -> UUID:
        """
        Validate recipient UUID.
        """

        return cls.validate_uuid(
            value,
            field_name="Recipient ID",
        )

    # ---------------------------------------------------------
    # Collections
    # ---------------------------------------------------------

    @classmethod
    def validate_recipient_ids(
        cls,
        values: Iterable[UUID | str],
    ) -> list[UUID]:
        """
        Validate recipient UUID collection.
        """

        recipients = cls.validate_uuid_list(
            values,
            field_name="Recipients",
            min_items=1,
        )

        cls.validate_collection(
            recipients,
            field_name="Recipients",
            min_items=1,
            max_items=cls.DEFAULT_MAX_RECIPIENTS,
        )

        return recipients

    @classmethod
    def validate_notification_ids(
        cls,
        values: Iterable[UUID | str],
    ) -> list[UUID]:
        """
        Validate notification UUID collection.
        """

        return cls.validate_uuid_list(
            values,
            field_name="Notification IDs",
            min_items=1,
        )

    # ---------------------------------------------------------
    # Enums
    # ---------------------------------------------------------

    @classmethod
    def validate_notification_type(
        cls,
        value: Any,
        *,
        enum_class: type[Enum],
    ) -> Enum:
        """
        Validate notification type.
        """

        return cls.validate_enum(
            value,
            enum_class=enum_class,
            field_name="Notification type",
        )

    @classmethod
    def validate_status(
        cls,
        value: Any,
        *,
        enum_class: type[Enum],
    ) -> Enum:
        """
        Validate notification status.
        """

        return cls.validate_enum(
            value,
            enum_class=enum_class,
            field_name="Notification status",
        )

    @classmethod
    def validate_priority(
        cls,
        value: Any,
        *,
        enum_class: type[Enum],
    ) -> Enum:
        """
        Validate notification priority.
        """

        return cls.validate_enum(
            value,
            enum_class=enum_class,
            field_name="Notification priority",
        )

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    @classmethod
    def validate_search_query(
        cls,
        value: str,
    ) -> str:
        """
        Validate notification search query.
        """

        return cls.validate_length(
            cls.normalize_string(value),
            field_name="Search query",
            min_length=1,
            max_length=255,
        )

    # ---------------------------------------------------------
    # Keywords
    # ---------------------------------------------------------

    @classmethod
    def validate_keywords(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate notification keywords.
        """

        return super().validate_keywords(
            values,
            min_items=1,
            max_items=cls.DEFAULT_MAX_KEYWORDS,
            max_length=50,
        )
        
            # ---------------------------------------------------------
    # Payload Helpers
    # ---------------------------------------------------------

    @classmethod
    def validate_create_payload(
        cls,
        *,
        title: str,
        message: str,
        recipient_ids: Iterable[UUID | str],
        notification_type: Any,
        notification_type_enum: type[Enum],
        status: Any,
        status_enum: type[Enum],
        priority: Any,
        priority_enum: type[Enum],
        sender_id: UUID | str | None = None,
        action_url: str | None = None,
    ) -> dict[str, Any]:
        """
        Validate notification creation payload.
        """

        payload: dict[str, Any] = {
            "title": cls.validate_title(title),
            "message": cls.validate_message(message),
            "recipient_ids": cls.validate_recipient_ids(
                recipient_ids,
            ),
            "notification_type": (
                cls.validate_notification_type(
                    notification_type,
                    enum_class=notification_type_enum,
                )
            ),
            "status": cls.validate_status(
                status,
                enum_class=status_enum,
            ),
            "priority": cls.validate_priority(
                priority,
                enum_class=priority_enum,
            ),
        }

        if sender_id is not None:
            payload["sender_id"] = cls.validate_sender_id(
                sender_id,
            )

        if action_url is not None:
            payload["action_url"] = cls.validate_action_url(
                action_url,
            )

        return payload

    @classmethod
    def validate_update_payload(
        cls,
        *,
        title: str | None = None,
        message: str | None = None,
        recipient_ids: Iterable[UUID | str] | None = None,
        notification_type: Any | None = None,
        notification_type_enum: type[Enum] | None = None,
        status: Any | None = None,
        status_enum: type[Enum] | None = None,
        priority: Any | None = None,
        priority_enum: type[Enum] | None = None,
        sender_id: UUID | str | None = None,
        action_url: str | None = None,
    ) -> dict[str, Any]:
        """
        Validate partial notification update payload.
        """

        payload: dict[str, Any] = {}

        if title is not None:
            payload["title"] = cls.validate_title(title)

        if message is not None:
            payload["message"] = cls.validate_message(
                message,
            )

        if recipient_ids is not None:
            payload["recipient_ids"] = (
                cls.validate_recipient_ids(
                    recipient_ids,
                )
            )

        if (
            notification_type is not None
            and notification_type_enum is not None
        ):
            payload["notification_type"] = (
                cls.validate_notification_type(
                    notification_type,
                    enum_class=notification_type_enum,
                )
            )

        if (
            status is not None
            and status_enum is not None
        ):
            payload["status"] = cls.validate_status(
                status,
                enum_class=status_enum,
            )

        if (
            priority is not None
            and priority_enum is not None
        ):
            payload["priority"] = cls.validate_priority(
                priority,
                enum_class=priority_enum,
            )

        if sender_id is not None:
            payload["sender_id"] = (
                cls.validate_sender_id(
                    sender_id,
                )
            )

        if action_url is not None:
            payload["action_url"] = (
                cls.validate_action_url(
                    action_url,
                )
            )

        return payload

    # ---------------------------------------------------------
    # Normalization Helpers
    # ---------------------------------------------------------

    @classmethod
    def normalize_title(
        cls,
        value: str,
    ) -> str:
        """
        Normalize notification title.
        """

        return cls.normalize_string(value)

    @classmethod
    def normalize_message(
        cls,
        value: str,
    ) -> str:
        """
        Normalize notification message.
        """

        return cls.normalize_string(value)

    @classmethod
    def normalize_keywords(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Normalize notification keywords.
        """

        return [
            cls.normalize_string(keyword)
            for keyword in values
        ]

    # ---------------------------------------------------------
    # Generic Helpers
    # ---------------------------------------------------------

    @classmethod
    def validate_identifier(
        cls,
        value: str,
    ) -> str:
        """
        Validate notification identifier.
        """

        return super().validate_identifier(
            value,
            field_name="Notification identifier",
            min_length=2,
            max_length=100,
        )

    @classmethod
    def validate_titles(
        cls,
        values: Iterable[str],
    ) -> list[str]:
        """
        Validate collection of notification titles.
        """

        titles = [
            cls.validate_title(title)
            for title in values
        ]

        cls.validate_collection(
            titles,
            field_name="Notification titles",
            min_items=1,
            max_items=100,
        )

        cls.ensure_unique(
            titles,
            field_name="Notification titles",
        )

        return titles


__all__ = [
    "NotificationValidator",
]