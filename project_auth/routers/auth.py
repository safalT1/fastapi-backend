from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from dependencies import get_db
from models.user import User
from auth.security import hash_password, verify_password
from auth.jwt import create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])


# ================= SIGNUP API =================
@router.post("/signup")
def signup(
    email: str,
    password: str,
    db: Session = Depends(get_db)
):
    # Create a new user object
    user = User(
        email=email,
        hashed_password=hash_password(password)
    )

    # Save user to database
    db.add(user)
    db.commit()

    return {"message": "User created"}



# ================= LOGIN API =================
@router.post("/login")
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    # Find user by email (username)
    user = db.query(User).filter(
        User.email == form.username
    ).first()

    # If user does not exist or password is incorrect
    if not user or not verify_password(
        form.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    # Create JWT token with user email and role
    token = create_access_token({
        "sub": user.email,
        "role": user.role
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }