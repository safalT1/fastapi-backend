from fastapi.responses import StreamingResponse
from fastapi import FastAPI

app = FastAPI()

def file_stream():
    for i in range(5):
        yield f"Line {i}\n"

@app.get("/stream")
def stream():
    return StreamingResponse(file_stream(), media_type="text/plain")