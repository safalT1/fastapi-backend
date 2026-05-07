from pydantic import BaseModel
class UserCreate(BaseModel):
    name: str  # User's name as a string
    email: str  # User's email as a string
    age: int  # User's age as an integer

class UserResponse(UserCreate):
    id: int  # User's ID as an integer, included in the response model

    class Config:
        orm_mode = True  # Enable ORM mode to work with SQLAlchemy models