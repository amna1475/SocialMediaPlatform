from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.token import Token
from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.utils.password_hash import hash_password, verify_password
from app.utils.jwt_handler import create_jwt_token

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):

    if db.query(User).filter(User.username == user_data.username).first():
        raise HTTPException(status_code=400, detail="Username already exists")

    if db.query(User).filter(User.email == user_data.email).first():
        raise HTTPException(status_code=400, detail="Email already exists")

    hashed_pwd = hash_password(user_data.password)

    # Default registration is always non-admin
    new_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_pwd,
        profile_info=user_data.profile_info,
        profile_picture=user_data.profile_picture,
        is_admin=False
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Include is_admin in JWT
    token = create_jwt_token(user_id=new_user.user_id, is_admin=new_user.is_admin)
    
    # Return user data including is_admin
    user_response = UserResponse(
        user_id=new_user.user_id,
        username=new_user.username,
        email=new_user.email,
        profile_info=new_user.profile_info,
        profile_picture=new_user.profile_picture,
        created_at=new_user.created_at,
        updated_at=new_user.updated_at,
        is_admin=new_user.is_admin
    )
    
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": user_response
    }

@router.post("/login", response_model=Token)
def login(user_data: UserLogin, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == user_data.email).first()

    if not user or not verify_password(user_data.password, user.hashed_password):
       raise HTTPException(status_code=401, detail="Invalid email or password")

    token = create_jwt_token(user_id=user.user_id, is_admin=user.is_admin)

    user_response = UserResponse(
    user_id=user.user_id,
    username=user.username,
    email=user.email,
    profile_info=user.profile_info,
    profile_picture=user.profile_picture,
    created_at=user.created_at,
    updated_at=user.updated_at,
    is_admin=user.is_admin
    )
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": user_response
    }
