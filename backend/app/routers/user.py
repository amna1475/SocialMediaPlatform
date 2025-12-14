from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.user import User
from app.dependencies import get_current_user
from pydantic import BaseModel
from typing import Optional

# Pydantic Schemas for response
class UserResponse(BaseModel):
    user_id: int
    username: str
    email: str
    profile_info: Optional[str] = None
    profile_picture: Optional[str] = None
    is_admin: bool 
    class Config:
        orm_mode = True

# Create Router
router = APIRouter(prefix="/users", tags=["Users"])

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Get All Users
# GET /users/
@router.get("/", response_model=list[UserResponse])
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()

# Get Current Logged-in User Profile
# GET /users/me
@router.get("/me", response_model=UserResponse)
def get_my_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return {
        "user_id": current_user.user_id,
        "username": current_user.username,
        "email": current_user.email,
        "profile_info": current_user.profile_info,
        "profile_picture": current_user.profile_picture,
        "is_admin": current_user.is_admin,  # ← Make sure this is here
        "created_at": current_user.created_at,
        "updated_at": current_user.updated_at
    }


# Get User by ID
# GET /users/{user_id}
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# Update User Profile
# PUT /users/update
class UpdateUserSchema(BaseModel):
    username: Optional[str] = None
    profile_info: Optional[str] = None
    profile_picture: Optional[str] = None


@router.put("/update", response_model=UserResponse)
def update_user(
    data: UpdateUserSchema,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if data.username:
        current_user.username = data.username
    if data.profile_info:
        current_user.profile_info = data.profile_info
    if data.profile_picture:
        current_user.profile_picture = data.profile_picture
    db.commit()
    db.refresh(current_user)

    return current_user

# Delete Account
# DELETE /users/delete
@router.delete("/delete")
def delete_account(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    db.delete(current_user)
    db.commit()

    return {"message": "Account deleted successfully"}
