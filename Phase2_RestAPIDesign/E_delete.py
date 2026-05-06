from fastapi import FastAPI

app = FastAPI()

#fake database for demonstration purposes
fake_user={
    1: {"name": "safal", "age": 30},
    2: {"name": "miraj", "age": 25},
    3: {"name": "suman", "age": 28},
}

@app.get("/users")
def get_users():
    return fake_user

#delete user by id
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id in fake_user:
        del fake_user[user_id]
        return {"message": f"User {user_id} deleted successfully!",
                "remaining_users": fake_user}
    else:
        return {"message": "User not found"}
    