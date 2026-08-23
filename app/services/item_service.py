"""Business logic — keep routes thin."""
from app.schemas.item import ItemCreate, ItemRead

_ITEMS: list[ItemRead] = []
_next_id = 1


def list_items() -> list[ItemRead]:
    return list(_ITEMS)


def create_item(payload: ItemCreate) -> ItemRead:
    global _next_id
    item = ItemRead(id=_next_id, title=payload.title, description=payload.description)
    _next_id += 1
    _ITEMS.append(item)
    return item
