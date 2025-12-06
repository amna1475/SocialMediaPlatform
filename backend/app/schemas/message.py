from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.schemas.user import User
class MessageBase(BaseModel):
    content: str

class MessageCreate(MessageBase):
    receiver_id: int

class Message(MessageBase):
    message_id: int
    sender_id: int
    receiver_id: int
    created_at: datetime
    is_read: int
    sender: Optional[User] = None
    receiver: Optional[User] = None
    
    class Config:
        from_attributes = True

