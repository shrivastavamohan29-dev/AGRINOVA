from sqlalchemy.orm import Session
from models.alert import Alert


def send_notification(
    db: Session,
    title: str,
    message: str,
    user_id: int | None = None,
    alert_type: str = "general",
    severity: str = "info",
) -> Alert:
    alert = Alert(
        user_id=user_id,
        title=title,
        message=message,
        alert_type=alert_type,
        severity=severity,
        is_read=False,
    )
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return alert


def get_user_notifications(db: Session, user_id: int, unread_only: bool = False) -> list[Alert]:
    query = db.query(Alert).filter((Alert.user_id == user_id) | (Alert.user_id == None))
    if unread_only:
        query = query.filter(Alert.is_read == False)
    return query.order_by(Alert.created_at.desc()).all()


def mark_notification_as_read(db: Session, alert_id: int) -> bool:
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if alert:
        alert.is_read = True
        db.commit()
        return True
    return False
