# Request body means sending JSON data to the API

"""
Data is sent via POST (or PUT/PATCH) like this:

{
    "name": "safal",
    "age": 24
}

What is a Pydantic model?

Pydantic is a Python library used in FastAPI to:
- Validate incoming data
- Convert data to the correct type
- Reject invalid data automatically
- Generate JSON schema (used in API docs)
"""

# step1: create a Pydantic model
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

# step2: use the model in a POST endpoint
@app.post("/users")
def create_user(user: User):
    return {"message": f"User {user.name} of age {user.age} created successfully!"}