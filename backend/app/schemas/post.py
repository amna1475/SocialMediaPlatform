from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class PostBase(BaseModel):
    text: Optional[str] = None
    media: Optional[str] = None

class PostCreate(PostBase):
    pass

class PostUpdate(BaseModel):
    text: Optional[str] = None
    media: Optional[str] = None

class Post(PostBase):
    post_id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    like_count: Optional[int] = 0
    comment_count: Optional[int] = 0
    user: Optional[dict] = None  # User info as dict to avoid circular imports
    likes: Optional[List[dict]] = None  # Likes as list of dicts
    comments: Optional[List[dict]] = None  # Comments as list of dicts
    
    class Config:
        from_attributes = True

