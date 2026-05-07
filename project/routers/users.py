from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from dependencies import get_db
import models
import schemas

router = APIRouter(
    prefix="/users",
    tags=["users"], 
)

@router.post("/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
''
@router.get("/")
def read_users(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users