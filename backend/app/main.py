from __future__ import annotations

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from uuid import UUID

from .models import Item, ItemCreate, ItemUpdate
from .store import InMemoryStore

app = FastAPI(title="Problem 5 - Crude Server", version="1.0.0")

# Allow your Vue dev server to call the API during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

store = InMemoryStore(items={})

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/items", response_model=list[Item])
def list_items():
    return store.list_items()

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: UUID):
    item = store.get_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    return item

@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate):
    return store.create_item(payload.name)

@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: UUID, payload: ItemUpdate):
    item = store.update_item(item_id, payload.name)
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    return item

@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: UUID):
    ok = store.delete_item(item_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Not found")
    return None
