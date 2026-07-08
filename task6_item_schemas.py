from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class ItemCreate(BaseModel):
    name: str
    price: float
    in_stock: bool


class ItemRead(BaseModel):
    name: str
    price: float
    in_stock: bool
    created_at: datetime


@app.post("/items", response_model=ItemRead)
def create_item(item: ItemCreate):
    new_item = ItemRead(
        name=item.name,
        price=item.price,
        in_stock=item.in_stock,
        created_at=datetime.now(),
    )
    return new_item
