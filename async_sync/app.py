from fastapi import FastAPI
import asyncio


app = FastAPI()

@app.get("/data")
async def async_example():
    await asyncio.sleep(2)  # Simulate a long-running operation
    return {"message": "Data received after 2 seconds"}