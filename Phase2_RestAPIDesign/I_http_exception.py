"""
Topic: HTTPException in FastAPI
run: uvicorn I_http_exception:app --reload
"""

from fastapi import FastAPI, HTTPException
app = FastAPI()

fake_users = {
    1: {"name": "Safal", "age": 30},
    2: {"name": "Miraj", "age": 25},
}
@app.get("/users/{user_id}")
def get_user(user_id: int):
    """Get user by ID. Raises HTTPException if user not found."""
    if user_id not in fake_users:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "user_id": user_id,
        "name": fake_users[user_id]["name"],
        "age": fake_users[user_id]["age"]
    }