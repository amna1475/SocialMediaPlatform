from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from app.schemas.user import User

class LikeBase(BaseModel):
    pass

class LikeCreate(LikeBase):
    post_id: int

class Like(LikeBase):
    like_id: int
    post_id: int
    user_id: int
    created_at: datetime
    user: Optional[User] = None
    
    class Config:
        from_attributes = True

