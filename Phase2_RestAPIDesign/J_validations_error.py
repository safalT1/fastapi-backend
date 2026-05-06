"""
Topic: validations and error handling in FastAPI
run: uvicorn J_validations_error:app --reload
"""
from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

# Pydantic model for user input validation
class User(BaseModel):
    name: str
    age: int    

@app.post("/users/")
def create_user(user: User):
    """Create a new user. Validates input using Pydantic model."""
    return {"message": "User created    successfully", "user": user}
