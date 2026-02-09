from __future__ import annotations
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from uuid import UUID

class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)

class ItemUpdate(BaseModel):
    name: str = Field(min_length=1, max_length=200)

class Item(BaseModel):
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
