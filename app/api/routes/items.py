from fastapi import APIRouter

from app.schemas.item import ItemCreate, ItemRead
from app.services import item_service

router = APIRouter(prefix="/api/v1/items", tags=["items"])


@router.get("", response_model=list[ItemRead])
def list_items():
    return item_service.list_items()


@router.post("", response_model=ItemRead, status_code=201)
def create_item(payload: ItemCreate):
    return item_service.create_item(payload)
