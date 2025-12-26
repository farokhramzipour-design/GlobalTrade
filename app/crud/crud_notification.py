from typing import List
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.notification import Notification
from app.schemas.notification import NotificationCreate

class CRUDNotification(CRUDBase[Notification, NotificationCreate, NotificationCreate]):
    def get_by_user(self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100) -> List[Notification]:
        return db.query(self.model).filter(Notification.user_id == user_id).order_by(Notification.created_at.desc()).offset(skip).limit(limit).all()
    
    def mark_as_read(self, db: Session, *, notification_id: int) -> Notification:
        notification = db.query(self.model).get(notification_id)
        if notification:
            notification.is_read = True
            db.commit()
            db.refresh(notification)
        return notification

notification = CRUDNotification(Notification)
