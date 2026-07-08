from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class UserCreate(BaseModel):
    name: str
    email: str
    age: int
@app.post("/users")
def create_user(user: UserCreate):
    return user
