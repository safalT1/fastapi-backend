#response model
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class UserResponse(BaseModel):
    message: str
    data: dict
    email: str

@app.get("/users/{user_id}", response_model=UserResponse)

def get_user(user_id: int):
    # Simulate fetching user data from a database
    user_data = {
        "id": user_id,
        "name": "safal",
        "age": 24,
       
    }
    return UserResponse(
        message="User fetched successfully!",
        data=user_data,
        email="safal@example.com",
        password="hashed_password"
    )


# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# # 🔹 Input model (used when creating user)
# class UserIn(BaseModel):
#     name: str
#     age: int
#     email: str
#     password: str


# # 🔹 Output model (safe – no password)
# class UserOut(BaseModel):
#     id: int
#     name: str
#     age: int
#     email: str


# # 🔹 Response wrapper
# class UserResponse(BaseModel):
#     message: str
#     data: UserOut


# # 🔹 Create user (POST)
# @app.post("/users/", response_model=UserResponse)
# def create_user(user: UserIn):
#     # Simulate DB save
#     fake_db_user = {
#         "id": 1,
#         "name": user.name,
#         "age": user.age,
#         "email": user.email,
#         "password": "hashed_password"  # stored internally
#     }

#     return {
#         "message": "User created successfully!",
#         "data": fake_db_user  # password will be filtered automatically
#     }


# # 🔹 Get user (GET)
# @app.get("/users/{user_id}", response_model=UserResponse)
# def get_user(user_id: int):
#     # Simulated DB data
#     fake_db_user = {
#         "id": user_id,
#         "name": "safal",
#         "age": 24,
#         "email": "safal@example.com",
#         "password": "hashed_password"  # exists internally
#     }

#     return {
#         "message": "User fetched successfully!",
#         "data": fake_db_user  # password removed automatically
#     }