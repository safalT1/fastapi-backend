from fastapi import FastAPI
app=FastAPI()

#static path
@app.get("/hello/world")

def static_route():
    return{"msg": "This is a static Route"}

#dynamic Route
@app.get("/hello/{name}")
def dainamic_route(name :str):
    return {"msg": f"Hello {name}, this is a dynamic Route"}