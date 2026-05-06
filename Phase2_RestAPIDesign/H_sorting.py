"""
Topic : sorting
run: uvicorn H_sorting:app --reload
"""

from fastapi import FastAPI
app = FastAPI() 

# fake data

items = [
    {"id": 1, "name": "Laptop", "price": 1000},
    {"id": 2, "name": "Mouse", "price": 25},
    {"id": 3, "name": "Keyboard", "price": 75},
    {"id": 4, "name": "Monitor", "price": 300}, 
]
#------------------------------------------------
# sorting API
#------------------------------------------------       

@app.get("/items/")
def get_items(sort_by: str = "price", order: str = "asc"):
    """sort_by: field to sort by (id, name, price)
       order: sorting order (asc or desc)"""

    # validate sort_by and order parameters
    if sort_by not in ["id", "name", "price"]:
        return {"error": "Invalid sort_by parameter"}
    if order not in ["asc", "desc"]:
        return {"error": "Invalid order parameter"}

    # sort the items based on sort_by and order
    sorted_items = sorted(items, key=lambda x: x[sort_by], 
                          reverse=(order == "desc"))
    
    return {"sort_by": sort_by,
            "order": order,
            "items": sorted_items}