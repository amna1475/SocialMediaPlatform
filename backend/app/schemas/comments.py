from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.schemas.user import User

class CommentBase(BaseModel):
    text: str

class CommentCreate(CommentBase):
    post_id: int

class Comment(CommentBase):
    comment_id: int
    post_id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    user: Optional[User] = None
    
    class Config:
        from_attributes = True
