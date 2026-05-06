from fastapi import FastAPI 
app = FastAPI()
@app.get("/user/{user_id}/order/{order_id}")

def get_order(user_id: int, order_id: int):
    return{"user_id": user_id, "order_id": order_id}

@app.get("/products/{name}")

def product(name:str):
    return{"product_name": name}