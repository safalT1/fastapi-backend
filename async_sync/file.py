from fastapi import UploadFile, File
from fastapi import FastAPI

app = FastAPI()
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    with open(file.filename, "wb") as f:
        f.write(await file.read())
    return {"filename": file.filename}