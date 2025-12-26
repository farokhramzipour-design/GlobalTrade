from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps

router = APIRouter()

@router.get("/", response_model=List[schemas.notification.Notification])
def read_notifications(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get current user's notifications.
    """
    notifications = crud.notification.get_by_user(db, user_id=current_user.id, skip=skip, limit=limit)
    return notifications

@router.put("/{id}/read", response_model=schemas.notification.Notification)
def mark_notification_read(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.user.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Mark a notification as read.
    """
    notification = crud.notification.get(db, id=id)
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")
    if notification.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
        
    notification = crud.notification.mark_as_read(db, notification_id=id)
    return notification

# Internal endpoint for system to trigger notifications
@router.post("/trigger", response_model=schemas.notification.Notification)
def trigger_notification(
    *,
    db: Session = Depends(deps.get_db),
    notification_in: schemas.notification.NotificationCreate,
    # In real app, restrict this to internal services or admins
    current_user: models.user.User = Depends(deps.get_current_active_user), 
) -> Any:
    """
    Trigger a new notification (e.g., from a background worker).
    """
    notification = crud.notification.create(db, obj_in=notification_in)
    return notification
