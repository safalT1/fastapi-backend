"""
Topic : Dependency  in FastAPI
run: uvicorn K_dependency_basic:app --reload
"""


from fastapi import FastAPI, Depends
app = FastAPI()

#this is helper function which will be used as dependency
def geta_user():
    return {"username": "safal", "email": "safal@example.com"}


#using this hhelper functon insde API
@app.get("/profile/")
def read_profile(user: dict = Depends(geta_user)):
    return {"message": "User profile retrieved successfully",
             "user": user}