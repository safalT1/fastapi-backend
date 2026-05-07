from fastapi import FastAPI , Depends, HTTPException,responses,status
from database import  engine
import models
from dependencies import get_db
from sqlalchemy.orm import Session
import schemas 

app = FastAPI()

# Create the database tables based on the models defined in models.py
# models.Base.metadata.create_all(bind=engine)


@app.post("/users/", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED )
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(name=user.name, 
                          email=user.email, 
                          age=user.age)  # Create a new User instance
    db.add(db_user)  # Add the new user to the database session
    db.commit()  # Commit the transaction to save the user in the database
    db.refresh(db_user)  # Refresh the instance to get the generated ID
    return db_user  # Return the created user as a response

@app.get("/users", response_model=list[schemas.UserResponse], status_code=status.HTTP_200_OK)
def get_users(db: Session = Depends(get_db)):
    users = db.query(models.User).all()  # Query all users from the database
    return users  # Return the list of users as a response

@app.put("/users/{user_id}", response_model=schemas.UserResponse, status_code=status.HTTP_200_OK)

def update_user(user_id: int, user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()  # Find the user by ID
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")  # Raise an error if user does not exist
    db_user.name = user.name  # Update the user's name
    db_user.email = user.email  # Update the user's email
    db_user.age = user.age  # Update the user's age
    db.commit()  # Commit the transaction to save changes in the database
    db.refresh(db_user)  # Refresh the instance to get updated data
    return db_user  # Return the updated user as a response

@app.delete("/users/{user_id}" ,status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()  # Find the user by ID
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")  # Raise an error if user does not exist
    db.delete(db_user)  # Delete the user from the database session
    db.commit()  # Commit the transaction to apply the deletion in the database
    return responses.Response(status_code=status.HTTP_204_NO_CONTENT)  # Return a response with no content status code