from celery import Celery

from app.core.config import settings

celery_app = Celery("microservice", broker=settings.redis_url, backend=settings.redis_url)


@celery_app.task
def send_notification(email: str, message: str) -> str:
    return f"Sent to {email}: {message}"
