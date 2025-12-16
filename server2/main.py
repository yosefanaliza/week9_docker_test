from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

app = FastAPI()

DB_PATH = "db/shopping_list.json"
BACKUP_PATH = "data/backup_shopping_list.json"


class ItemCreate(BaseModel):
    name: str
    quantity: int


class Item(BaseModel):
    id: int
    name: str
    quantity: int


def load_items(path: str) -> list:
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            json.dump([], f)
        return []
    with open(path, "r") as f:
        return json.load(f)


def save_items(items: list, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(items, f, indent=2)


@app.get("/items")
def get_items() -> list:
    return load_items(DB_PATH)


@app.post("/items")
def add_item(item: ItemCreate) -> Item:
    items = load_items(DB_PATH)
    new_id = max((i["id"] for i in items), default=0) + 1
    new_item = {"id": new_id, "name": item.name, "quantity": item.quantity}
    items.append(new_item)
    save_items(items, DB_PATH)
    return new_item


@app.get("/backup")
def get_backup() -> list:
    return load_items(BACKUP_PATH)


@app.post("/backup/save")
def save_backup() -> dict:
    items = load_items(DB_PATH)
    save_items(items, BACKUP_PATH)
    return {"message": "Backup saved successfully", "items_count": len(items)}
