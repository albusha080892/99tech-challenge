from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, List, Optional
from uuid import UUID, uuid4

from .models import Item

def now_utc() -> datetime:
    return datetime.now(timezone.utc)

@dataclass
class InMemoryStore:
    items: Dict[UUID, Item]

    def list_items(self) -> List[Item]:
        # stable ordering by created_at (optional)
        return sorted(self.items.values(), key=lambda x: x.created_at)

    def get_item(self, item_id: UUID) -> Optional[Item]:
        return self.items.get(item_id)

    def create_item(self, name: str) -> Item:
        t = now_utc()
        item = Item(id=uuid4(), name=name.strip(), created_at=t, updated_at=t)
        self.items[item.id] = item
        return item

    def update_item(self, item_id: UUID, name: str) -> Optional[Item]:
        existing = self.items.get(item_id)
        if not existing:
            return None
        updated = existing.model_copy(update={"name": name.strip(), "updated_at": now_utc()})
        self.items[item_id] = updated
        return updated

    def delete_item(self, item_id: UUID) -> bool:
        return self.items.pop(item_id, None) is not None
