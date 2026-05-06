#Topic: Reusable Dependency
#run: uvicorn L_reusable_dependency:app --reload

"""“Imagine 10 APIs need user data.”
“Without Depends, we repeat code.”
“With Depends, we reuse code.”"""


from fastapi import FastAPI, Depends
app = FastAPI()

#this is helper function which will be used as dependency
def geta_user():
    return {"username": "safal", "role": "admin"}

# --------------------------------------------------
# API 1: Dashboard
# --------------------------------------------------

@app.get("/dashboard/")
def read_dashboard(user: dict = Depends(geta_user)):    
    return {"message": f"Welcome to the dashboard, {user["username"]}!",
             "role" : user["role"] }

# --------------------------------------------------
# API 2: Settings
# --------------------------------------------------    
@app.get("/settings/")
def read_settings(user: dict = Depends(geta_user)):
    return {"message": f"well come to setting page",
             "user": user}
