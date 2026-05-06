# run: uvicorn G_filtiring:app --reload

from fastapi import FastAPI
from typing import Optional

app = FastAPI()

# fake data (fixed spacing issue)
Products_db = [
    {"id": 1, "name": "iphone", "category": "phone"},
    {"id": 2, "name": "samsung", "category": "phone"},
    {"id": 3, "name": "macbook", "category": "laptop"},
    {"id": 4, "name": "dell", "category": "laptop"},  # fixed here
    {"id": 5, "name": "ipad", "category": "tablet"},
]

@app.get("/products/")
def get_products(category: Optional[str] = None):
    if category is None:
        return {"message": "No category provided", "data": Products_db}
    filtered_products = [product for product in Products_db 
                         if product["category"] == category]
    return {"message": f"Products in category '{category}'", 
            "data": filtered_products}