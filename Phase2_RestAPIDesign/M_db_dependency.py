"""
Topic: DB Dependency (BEGINNER VERSION)

Run:
uvicorn M_db_dependency:app --reload

Goal:
Show how FastAPI automatically provides database access
using Depends()
"""
"""“Every API needs database connection.”
“Depends gives it automatically."""

from fastapi import FastAPI, Depends

app = FastAPI()

# ----------------------------------------
# This function PREPARES database access
# ----------------------------------------
def get_db():
    # In real apps, this would connect to a database
    return "Database connection ready"

# ----------------------------------------
# API that uses the database dependency
# ----------------------------------------
@app.get("/users/")
def read_users(db: str = Depends(get_db)):
    # In real apps, you would use 'db' to query the database
    return {"message": "Users retrieved successfully", 
            "db_status": db}
