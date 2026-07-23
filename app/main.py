from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Locust Project")


class ItemIn(BaseModel):
    name: str


class Item(BaseModel):
    id: int
    name: str


_db: list[Item] = []
_next_id = 1


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/items")
def list_items():
    return _db


@app.post("/items", status_code=201)
def create_item(body: ItemIn):
    global _next_id
    item = Item(id=_next_id, name=body.name)
    _next_id += 1
    _db.append(item)
    return item


@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in _db:
        if item.id == item_id:
            return item
    raise HTTPException(404, "Item not found")


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    global _db
    before = len(_db)
    _db = [item for item in _db if item.id != item_id]
    if len(_db) == before:
        raise HTTPException(404, "Item not found")
    return {"deleted": item_id}
