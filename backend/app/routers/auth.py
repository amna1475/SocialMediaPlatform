from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app.database import get_db
from app.models.user import User
from app.schemas.token import Token
from app.schemas.user import UserCreate
from app.utils.password_hash import hash_password, verify_password
from app.utils.jwt_handler import create_jwt_token

router = APIRouter(prefix="/auth", tags=["Authentication"])

# REGISTER
@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user and return JWT token immediately."""

    # Check if username exists
    if db.query(User).filter(User.username == user_data.username).first():
        raise HTTPException(status_code=400, detail="Username already registered")

    # Check if email exists
    if db.query(User).filter(User.email == user_data.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    # Hash the password
    hashed_password = hash_password(user_data.password)

    # Create the user in DB
    db_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password,
        profile_info=user_data.profile_info,
        profile_picture=user_data.profile_picture
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    # Create JWT token
    access_token = create_jwt_token(user_id=db_user.user_id)

    return {"access_token": access_token, "token_type": "bearer"}

# LOGIN 
@router.post("/login", response_model=Token)
def login(user_data: UserCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == user_data.username).first()
    if not user or not verify_password(user_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )
    access_token = create_jwt_token(user_id=user.user_id)
    return {"access_token": access_token, "token_type": "bearer"}