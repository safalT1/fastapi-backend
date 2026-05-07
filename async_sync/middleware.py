from fastapi import Request
from fastapi import FastAPI

app = FastAPI()
@app.middleware("http")
async def log_requests(request: Request, call_next):
    print("Request URL:", request.url)
    response = await call_next(request)
    return response

@app.get("/")
def home():
    return {"message": "Hello Middleware"}