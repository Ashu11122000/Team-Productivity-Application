"""
Celery application configuration.

This module creates and configures the shared Celery application
used throughout the Team Productivity Platform.

Responsibilities:
- Configure Celery
- Configure Redis broker/backend
- Configure task serialization
- Configure timezone
- Auto-discover task modules
"""

from __future__ import annotations

from celery import Celery

from app.core.config import settings

celery_app = Celery(
    settings.APP_NAME,
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
)

celery_app.conf.update(
    # ------------------------------------------------------------------
    # Serialization
    # ------------------------------------------------------------------
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],

    # ------------------------------------------------------------------
    # Time
    # ------------------------------------------------------------------
    enable_utc=True,
    timezone="UTC",

    # ------------------------------------------------------------------
    # Task Tracking
    # ------------------------------------------------------------------
    task_track_started=True,
    task_ignore_result=False,
    result_expires=3600,

    # ------------------------------------------------------------------
    # Worker
    # ------------------------------------------------------------------
    worker_prefetch_multiplier=1,
    worker_max_tasks_per_child=100,

    # ------------------------------------------------------------------
    # Reliability
    # ------------------------------------------------------------------
    task_acks_late=True,
    task_reject_on_worker_lost=True,

    # ------------------------------------------------------------------
    # Retry
    # ------------------------------------------------------------------
    broker_connection_retry_on_startup=True,

    # ------------------------------------------------------------------
    # Imports
    # ------------------------------------------------------------------
    imports=(
        "app.tasks.cleanup_tasks",
        "app.tasks.email_tasks",
    ),
)

celery_app.autodiscover_tasks(
    [
        "app.tasks",
    ]
)