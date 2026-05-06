from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional     

app = FastAPI()

class User(BaseModel):
    name: str
    age: Optional[int] = None


@app.post("/users/")
def create_user(user: User):
    if user.age is not None:
        return {"message": f"User {user.name} of age {user.age} created successfully!"}
    else:
        return {"message": f"User {user.name} created successfully without age!"}       
    