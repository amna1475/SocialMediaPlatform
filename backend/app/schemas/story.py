from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.schemas.user import User

class StoryBase(BaseModel):
    media: str
    expiration_time: datetime

class StoryCreate(StoryBase):
    pass

class Story(StoryBase):
    story_id: int
    user_id: int
    created_at: datetime
    user: Optional[User] = None
    
    class Config:
        from_attributes = True

