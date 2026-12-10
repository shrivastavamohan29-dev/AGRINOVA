from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from services.notification_service import get_user_notifications, mark_notification_as_read
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications & Alerts"],
)


@router.get("/")
def get_notifications(
    unread_only: bool = Query(default=False),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    alerts = get_user_notifications(db, current_user.id, unread_only=unread_only)
    return alerts


@router.put("/{alert_id}/read")
def mark_read(
    alert_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    success = mark_notification_as_read(db, alert_id)
    return {"success": success, "message": "Notification marked as read"}
