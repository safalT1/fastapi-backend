from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class User(BaseModel):
    name: str = Field(min_length=3)
    age: int = Field(gt=0, lt=120)


@app.post("/users/")
def create_user(user: User):
    return {
        "message": f"User {user.name} of age {user.age} created successfully!"
    }