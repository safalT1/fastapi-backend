from fastapi import FastAPI
app=FastAPI()

#query parameter
@app.get("/items")

def get_items(name: str = None):
    if name:
        return {"items": f"you searched for {name}"} 
    return {"items": "you did not search for anything"}

@app.get("/products")
def get_products(category: str = None, price: float = None):
    if category and price:
        return {"products": f"you searched for {category} with price {price}"}
    elif category:
        return {"products": f"you searched for {category}"}
    elif price:
        return {"products": f"you searched for products with price {price}"}
    else:
        return {"products": "you did not search for anything"}