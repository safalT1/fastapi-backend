from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Adress(BaseModel):
    city: str
    country: str    

class User(BaseModel):  
    name: str
    age: int
    email: str
    address: Adress

@app.post("/users/")
def create_user(user: User):
    return user