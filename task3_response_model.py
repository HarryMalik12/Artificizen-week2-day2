from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class UserCreate(BaseModel):
    name: str
    email: str
    age: int


class UserRead(BaseModel):
    id: int
    name: str
    email: str
    age: int

next_id = 1


@app.post("/users", response_model=UserRead)
def create_user(user: UserCreate):
    global next_id
    new_user = UserRead(id=next_id, name=user.name, email=user.email, age=user.age)
    next_id += 1
    return new_user
