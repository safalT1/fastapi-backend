from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


#fake database for demonstration purposes
fake_user={
    1: {"name": "safal", "age": 30},
}
#Pydantic models for PUT 
class UserPut(BaseModel):
    name: str
    age: int

@app.put("/users/{user_id}")
def update_user(user_id: int, user: UserPut):
    if user_id in fake_user:
        fake_user[user_id] = user.dict()
        return {"message": f"User {user_id} updated successfully!"}
    else:
        return {"message": "User not found"}
    

#Pydantic model for PATCH (all fields optional)
class UserPatch(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None

@app.patch("/users/{user_id}")
def patch_user(user_id: int, user: UserPatch):
    stored_user = fake_user[user_id]

    #update name only if provided
    if user.name is not None and user.name.strip() != "":
        stored_user["name"] = user.name
    #update age only if provided
    if user.age is not None:
        stored_user["age"] = user.age
    return {"message": f"User {user_id} patched successfully!",
            "user": stored_user}
