from typing import Optional
from datetime import datetime
from pydantic import BaseModel
from app.models.notification import NotificationType

class NotificationBase(BaseModel):
    user_id: int
    title: str
    message: str
    type: NotificationType = NotificationType.INFO
    related_object_type: Optional[str] = None
    related_object_id: Optional[int] = None

class NotificationCreate(NotificationBase):
    pass

class Notification(NotificationBase):
    id: int
    is_read: bool
    created_at: datetime

    class Config:
        from_attributes = True
