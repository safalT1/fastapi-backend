from fastapi import FastAPI

app = FastAPI()
fake_user=[
    {"id": 1, "name": "safal", "age": 30},
    {"id": 2, "name": "miraj", "age": 25},
]

@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in fake_user:
        if user["id"] == user_id:
            return user
    return {"message": "User not found"}