from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello FastAPI, I am coming from Laravel!"}

#Path Parameter
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"message": f"user id is {user_id}"}

#Query Parameter

@app.get("/posts")
def get_posts(limit: int = 10, page: int =1):
    return {"message": f"Showing {limit} posts from page {page}"}


class Item(BaseModel):
    name: str
    price: float
    is_offer: bool = False

@app.post("/items")
def create_items(item: Item):
    return {"message": f"Successfully created {item.name}", "price_is": item.price}
