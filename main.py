from locale import strcoll
from fastapi import FastAPI, Body
from pydantic import BaseModel

app = FastAPI()

items = []

@app.get("/")
def root():
    return {"hello": "world"}

@app.post("/items")
def create_item(item: str):
    items.append(item)
    return items

@app.get("/items")
def list_items(limit : int = 10):
    return items[0:limit]

@app.get("/items/{item_id}")
def get_item(item_id: int):
    try:
        return items[item_id]
    except IndexError:
        return {"error": "Item not found"}
