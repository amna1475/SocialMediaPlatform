from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.user import User
from app.routers.auth import get_current_user
from pydantic import BaseModel
from typing import Optional

# Pydantic Schemas for response
class UserResponse(BaseModel):
    user_id: int
    username: str
    email: str
    profile_info: Optional[str] = None
    profile_picture: Optional[str] = None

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

# 1️⃣ Get All Users
# GET /users/
@router.get("/", response_model=list[UserResponse])
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()

# 2️⃣ Get Current Logged-in User Profile
# GET /users/me
@router.get("/me", response_model=UserResponse)
def get_my_profile(
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.user_id == user_id).first()
    return user

# 3️⃣ Get User by ID
# GET /users/{user_id}
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# 4️⃣ Update User Profile
# PUT /users/update
class UpdateUserSchema(BaseModel):
    username: Optional[str] = None
    profile_info: Optional[str] = None
    profile_picture: Optional[str] = None


@router.put("/update", response_model=UserResponse)
def update_user(
    data: UpdateUserSchema,
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.user_id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if data.username:
        user.username = data.username
    if data.profile_info:
        user.profile_info = data.profile_info
    if data.profile_picture:
        user.profile_picture = data.profile_picture
    db.commit()
    db.refresh(user)

    return user

# 5️⃣ Delete Account
# DELETE /users/delete
@router.delete("/delete")
def delete_account(
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.user_id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()

    return {"message": "Account deleted successfully"}
