from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from app.schemas.user import User

class FollowBase(BaseModel):
    pass

class FollowCreate(FollowBase):
    followee_id: int

class Follow(FollowBase):
    follow_id: int
    follower_id: int
    followee_id: int
    created_at: datetime
    follower: Optional[User] = None
    followee: Optional[User] = None
    
    class Config:
        from_attributes = True

