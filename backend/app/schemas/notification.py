from pydantic import BaseModel
from datetime import datetime

class NotificationBase(BaseModel):
    type: str
    content: str

class NotificationCreate(NotificationBase):
    user_id: int

class Notification(NotificationBase):
    notification_id: int
    user_id: int
    created_at: datetime
    is_read: int
    
    class Config:
        from_attributes = True

