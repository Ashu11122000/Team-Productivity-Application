"""
Celery application configuration.

This module creates and configures the shared Celery application
used throughout the Team Productivity Platform.

Responsibilities:
- Configure Celery
- Configure Redis broker/backend
- Configure serialization
- Configure task routing
- Configure worker behavior
- Configure task execution
- Configure timezone
- Auto-discover task modules
"""

from __future__ import annotations

from celery import Celery
from kombu import Exchange, Queue

from app.core.config import settings

# =============================================================================
# Celery Application
# =============================================================================

celery_app = Celery(
    settings.APP_NAME,
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
)

# =============================================================================
# Exchanges
# =============================================================================

default_exchange = Exchange(
    "default",
    type="direct",
)

email_exchange = Exchange(
    "email",
    type="direct",
)

notification_exchange = Exchange(
    "notification",
    type="direct",
)

file_exchange = Exchange(
    "file",
    type="direct",
)

analytics_exchange = Exchange(
    "analytics",
    type="direct",
)

ai_exchange = Exchange(
    "ai",
    type="direct",
)

# =============================================================================
# Queues
# =============================================================================

task_queues = (
    Queue(
        "default",
        default_exchange,
        routing_key="default",
    ),
    Queue(
        "email",
        email_exchange,
        routing_key="email",
    ),
    Queue(
        "notification",
        notification_exchange,
        routing_key="notification",
    ),
    Queue(
        "file",
        file_exchange,
        routing_key="file",
    ),
    Queue(
        "analytics",
        analytics_exchange,
        routing_key="analytics",
    ),
    Queue(
        "ai",
        ai_exchange,
        routing_key="ai",
    ),
)

# =============================================================================
# Celery Configuration
# =============================================================================

celery_app.conf.update(

    # -------------------------------------------------------------------------
    # Serialization
    # -------------------------------------------------------------------------

    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],

    # -------------------------------------------------------------------------
    # Time
    # -------------------------------------------------------------------------

    enable_utc=True,
    timezone="UTC",

    # -------------------------------------------------------------------------
    # Result Backend
    # -------------------------------------------------------------------------

    result_expires=settings.CACHE_DEFAULT_TTL,
    result_persistent=False,

    # -------------------------------------------------------------------------
    # Task Execution
    # -------------------------------------------------------------------------

    task_track_started=True,
    task_ignore_result=False,
    task_store_errors_even_if_ignored=True,

    # -------------------------------------------------------------------------
    # Reliability
    # -------------------------------------------------------------------------

    task_acks_late=True,
    task_reject_on_worker_lost=True,
    task_publish_retry=True,
    task_publish_retry_policy={
        "max_retries": 3,
        "interval_start": 0,
        "interval_step": 0.2,
        "interval_max": 1,
    },

    # -------------------------------------------------------------------------
    # Worker
    # -------------------------------------------------------------------------

    worker_prefetch_multiplier=1,
    worker_max_tasks_per_child=100,
    worker_send_task_events=True,
    worker_disable_rate_limits=False,

    # -------------------------------------------------------------------------
    # Broker
    # -------------------------------------------------------------------------

    broker_connection_retry=True,
    broker_connection_retry_on_startup=True,
    broker_connection_max_retries=None,
    broker_pool_limit=10,
    broker_heartbeat=30,

    # -------------------------------------------------------------------------
    # Task Limits
    # -------------------------------------------------------------------------

    task_soft_time_limit=300,
    task_time_limit=600,

    # -------------------------------------------------------------------------
    # Default Queue
    # -------------------------------------------------------------------------

    task_default_queue="default",
    task_default_exchange="default",
    task_default_exchange_type="direct",
    task_default_routing_key="default",

    # -------------------------------------------------------------------------
    # Queues
    # -------------------------------------------------------------------------

    task_queues=task_queues,

    # -------------------------------------------------------------------------
    # Task Routing
    # -------------------------------------------------------------------------

    task_routes={
        "app.tasks.email_tasks.*": {
            "queue": "email",
            "routing_key": "email",
        },
        "app.tasks.notification_tasks.*": {
            "queue": "notification",
            "routing_key": "notification",
        },
        "app.tasks.cleanup_tasks.*": {
            "queue": "default",
            "routing_key": "default",
        },
        "app.tasks.file_tasks.*": {
            "queue": "file",
            "routing_key": "file",
        },
        "app.tasks.image_tasks.*": {
            "queue": "file",
            "routing_key": "file",
        },
        "app.tasks.analytics_tasks.*": {
            "queue": "analytics",
            "routing_key": "analytics",
        },
        "app.tasks.ai_tasks.*": {
            "queue": "ai",
            "routing_key": "ai",
        },
    },

    # -------------------------------------------------------------------------
    # Imports
    # -------------------------------------------------------------------------

    imports=(
        "app.tasks.cleanup_tasks",
        "app.tasks.email_tasks",
        "app.tasks.notification_tasks",
        "app.tasks.file_tasks",
        "app.tasks.image_tasks",
        "app.tasks.analytics_tasks",
        "app.tasks.ai_tasks",
    ),
)

# =============================================================================
# Auto Discovery
# =============================================================================

celery_app.autodiscover_tasks(
    [
        "app.tasks",
    ]
)