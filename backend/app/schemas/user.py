from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
# Common fields shared by multiple schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr
    profile_info: Optional[str] = None
    profile_picture: Optional[str] = None

# Used ONLY for user registration
class UserCreate(UserBase):
    password: str

# Used ONLY for login
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Used for updating user profile
class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    profile_info: Optional[str] = None
    profile_picture: Optional[str] = None
    password: Optional[str] = None

# Safe user data returned to frontend
class UserResponse(UserBase):
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    is_admin: bool
    class Config:
        from_attributes = True

# Used internally (NEVER return to frontend)
class UserInDB(UserResponse):
    hashed_password: str