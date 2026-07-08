from fastapi import FastAPI
from pydantic import BaseModel, field_validator

app = FastAPI()


class UserCreate(BaseModel):
    name: str
    email: str
    age: int

    @field_validator("name")
    @classmethod
    def name_must_not_contain_numbers(cls, value):
        if any(char.isdigit() for char in value):
            raise ValueError("name must not contain numbers")
        return value


@app.post("/users")
def create_user(user: UserCreate):
    return user
