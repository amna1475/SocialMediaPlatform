from pydantic import BaseModel
from typing import Optional
from app.schemas.user import UserResponse

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: Optional[UserResponse] = None
    is_admin: Optional[bool] = None

class TokenData(BaseModel):
    user_id: Optional[int] = None
    username: Optional[str] = None

