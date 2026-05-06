# 🔹 Why dependencies are used
# They help you:
# - reuse code
# - keep endpoints clean
# - handle common tasks like:
#   - authentication
#   - database connection
#   - validation

from fastapi import FastAPI, Depends
from typing import Annotated

app = FastAPI()

def get_current_user():
    return {"username": "safal", "role": "admin"}

user_dependency = Annotated[dict, Depends(get_current_user)]

@app.get("/profile")

def read_profile(current_user: user_dependency):
    return {"message": f"Hello {current_user['username']}! Your role is {current_user['role']}."}   


@app.get("/dashboard")
def read_dashboard(current_user: user_dependency):
    return {"message": f"Welcome to the dashboard, {current_user['username']}!"}    




# from fastapi import FastAPI, Depends
# from typing import Annotated
# from pydantic import BaseModel

# # Create FastAPI app
# app = FastAPI()


# # 🔹 User model (structure of user data)
# # This defines what a "User" looks like
# # It ensures:
# # - username is string
# # - role is string
# class User(BaseModel):
#     username: str
#     role: str


# # 🔹 Dependency function
# # This function acts like a "provider" of data
# # It returns user data (in real apps: from DB or token)
# def get_current_user() -> User:
#     return User(username="safal", role="admin")


# # 🔹 Annotated dependency
# # This line connects:
# # - TYPE → User
# # - SOURCE → Depends(get_current_user)
# #
# # Meaning:
# # "current_user will be a User, and FastAPI should get it
# # by running get_current_user()"
# user_dependency = Annotated[User, Depends(get_current_user)]


# # 🔹 API endpoint
# @app.get("/profile")
# def read_profile(current_user: user_dependency):
#     # 🔥 IMPORTANT FLOW (DATA INJECTION)

#     # 1. Client calls: /profile
#     # 2. FastAPI sees: current_user needs dependency
#     # 3. FastAPI runs: get_current_user()
#     # 4. It gets: User(username="safal", role="admin")
#     # 5. It injects that into current_user

#     # So here:
#     # current_user = User(username="safal", role="admin")

#     return {
#         # Access data like object (not dict)
#         "message": f"Hello {current_user.username}! Your role is {current_user.role}."
#     }