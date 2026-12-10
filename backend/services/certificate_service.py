import uuid
from datetime import date
from sqlalchemy.orm import Session
from models.certificate import Certificate
from models.seminar import Seminar
from models.user import User


def issue_certificate_for_seminar(
    db: Session,
    user_id: int,
    seminar_id: int,
) -> Certificate:
    existing = (
        db.query(Certificate)
        .filter(Certificate.user_id == user_id, Certificate.seminar_id == seminar_id)
        .first()
    )
    if existing:
        return existing

    user = db.query(User).filter(User.id == user_id).first()
    seminar = db.query(Seminar).filter(Seminar.id == seminar_id).first()
    user_name = user.name if user else "Participant"
    seminar_title = seminar.title if seminar else "Agricultural Masterclass"

    cert_code = f"AGX-CERT-{uuid.uuid4().hex[:8].upper()}"
    cert = Certificate(
        certificate_code=cert_code,
        user_id=user_id,
        seminar_id=seminar_id,
        title=f"Certificate of Participation - {seminar_title}",
        recipient_name=user_name,
        issued_date=str(date.today()),
        certificate_url=f"/certificates/verify/{cert_code}",
    )
    db.add(cert)
    db.commit()
    db.refresh(cert)
    return cert
