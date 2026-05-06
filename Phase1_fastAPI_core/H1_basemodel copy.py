# 🔹 What is BaseModel? (Pydantic)

# BaseModel is a class from Pydantic used to define the structure of data.

# 🔹 Important points to remember:

# 1. Data validation
#    - Checks if incoming data is correct (type, format)

# 2. Type conversion
#    - Automatically converts data
#    - Example: "24" → 24

# 3. Error handling
#    - Rejects invalid data with clear error messages

# 4. Defines data structure
#    - Tells FastAPI what fields are required
#    - Example: name: str, age: int

# 5. Works with FastAPI request body
#    - Used to receive JSON data from client

# 6. Used for response models
#    - Controls what data is returned to user
#    - Helps hide sensitive data (like password)

# 7. Auto API documentation
#    - FastAPI uses it to generate /docs (Swagger UI)

# 8. Cleaner and safer code
#    - Avoids using raw dict
#    - Makes code structured and professional

# 🔹 Simple idea:
# BaseModel = "data structure + validation + safety"

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

@app.post("/users/")
def create_user(user: User):
    return user