from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.seminar import Seminar
from models.seminar_participant import SeminarParticipant
from models.seminar_attendance import SeminarAttendance
from models.seminar_feedback import SeminarFeedback
from models.seminar_request import SeminarRequest
from services.certificate_service import issue_certificate_for_seminar


def register_participant(db: Session, seminar_id: int, user_id: int) -> SeminarParticipant:
    seminar = db.query(Seminar).filter(Seminar.id == seminar_id).first()
    if not seminar:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Seminar not found")

    existing = (
        db.query(SeminarParticipant)
        .filter(SeminarParticipant.seminar_id == seminar_id, SeminarParticipant.user_id == user_id)
        .first()
    )
    if existing:
        return existing

    reg = SeminarParticipant(seminar_id=seminar_id, user_id=user_id, registration_status="registered")
    db.add(reg)
    db.commit()
    db.refresh(reg)
    return reg


def mark_attendance_and_certify(db: Session, seminar_id: int, user_id: int) -> dict:
    # Mark attendance
    att = (
        db.query(SeminarAttendance)
        .filter(SeminarAttendance.seminar_id == seminar_id, SeminarAttendance.user_id == user_id)
        .first()
    )
    if not att:
        att = SeminarAttendance(seminar_id=seminar_id, user_id=user_id, attended=True)
        db.add(att)
        db.commit()

    # Automatically issue certificate upon verified attendance
    cert = issue_certificate_for_seminar(db, user_id, seminar_id)
    return {
        "attendance_recorded": True,
        "certificate_issued": True,
        "certificate_code": cert.certificate_code,
    }
