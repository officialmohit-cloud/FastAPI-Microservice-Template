from fastapi import APIRouter

from app.core.config import settings
from app.schemas.item import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health():
    return HealthResponse(status="ok", service=settings.app_name)


@router.get("/ready", response_model=HealthResponse)
def ready():
    return HealthResponse(status="ready", service=settings.app_name)
