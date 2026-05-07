from fastapi import BackgroundTasks
from fastapi import FastAPI

app = FastAPI()
def send_email(email: str):
    print(f"Email sent to {email}")

@app.post("/signup")
def signup(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email, email)
    return {"message": "User created"}