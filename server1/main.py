from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

app = FastAPI()

DB_PATH = "db/shopping_list.json"


class ItemCreate(BaseModel):
    name: str
    quantity: int


class Item(BaseModel):
    id: int
    name: str
    quantity: int


def load_items() -> list:
    if not os.path.exists(DB_PATH):
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        with open(DB_PATH, "w") as f:
            json.dump([], f)
        return []
    with open(DB_PATH, "r") as f:
        return json.load(f)


def save_items(items: list) -> None:
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with open(DB_PATH, "w") as f:
        json.dump(items, f, indent=2)


@app.get("/items")
def get_items() -> list:
    return load_items()


@app.post("/items")
def add_item(item: ItemCreate) -> Item:
    items = load_items()
    new_id = max((i["id"] for i in items), default=0) + 1
    new_item = {"id": new_id, "name": item.name, "quantity": item.quantity}
    items.append(new_item)
    save_items(items)
    return new_item
