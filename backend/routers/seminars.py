from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from database import get_db
from models.seminar import Seminar
from models.seminar_request import SeminarRequest
from models.seminar_feedback import SeminarFeedback
from models.user import User
from schemas.seminar import (
    SeminarCreate,
    SeminarResponse,
    SeminarRequestCreate,
    SeminarFeedbackCreate,
)
from services.seminar_service import register_participant, mark_attendance_and_certify
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/seminars",
    tags=["Seminars & Knowledge Network"],
)


@router.get("/", response_model=list[SeminarResponse])
def get_seminars(
    status_filter: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(Seminar).filter(Seminar.is_active == True)
    if status_filter:
        query = query.filter(Seminar.status == status_filter)
    results = query.all()

    # Seed an initial seminar if empty
    if not results:
        first_user = db.query(User).first()
        uid = first_user.id if first_user else 1
        default_sem = Seminar(
            institution_id=1,
            organizer_id=uid,
            title="Modern Soil Health & Nano-Urea Application",
            topic="Agronomy & Fertilizer Optimization",
            description="Comprehensive seminar on organic soil replenishment and precision drone application.",
            speaker_name="Dr. R. K. Sharma (ICAR)",
            date="2026-10-15",
            time="10:30 AM",
            venue="AgriNexa Live Auditorium & Virtual Stream",
            max_participants=250,
            status="scheduled",
        )
        db.add(default_sem)
        db.commit()
        results = [default_sem]

    return results


@router.post("/", response_model=SeminarResponse, status_code=status.HTTP_201_CREATED)
def create_seminar(
    data: SeminarCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    seminar = Seminar(
        institution_id=data.institution_id,
        organizer_id=current_user.id,
        title=data.title,
        topic=data.topic,
        description=data.description,
        speaker_name=data.speaker_name,
        date=data.date,
        time=data.time,
        venue=data.venue,
        max_participants=data.max_participants,
        status="scheduled",
    )
    db.add(seminar)
    db.commit()
    db.refresh(seminar)
    return seminar


@router.post("/{seminar_id}/register")
def register_for_seminar(
    seminar_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    part = register_participant(db, seminar_id, current_user.id)
    return {
        "message": "Successfully registered for seminar",
        "registration_id": part.id,
        "status": part.registration_status,
    }


@router.post("/{seminar_id}/attend")
def record_attendance(
    seminar_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Mark attendance and automatically generate certificate."""
    res = mark_attendance_and_certify(db, seminar_id, current_user.id)
    return res


@router.post("/{seminar_id}/feedback")
def submit_feedback(
    seminar_id: int,
    data: SeminarFeedbackCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    fb = SeminarFeedback(
        seminar_id=seminar_id,
        user_id=current_user.id,
        rating=data.rating,
        comments=data.comments,
    )
    db.add(fb)
    db.commit()
    return {"message": "Feedback submitted successfully"}


@router.post("/requests")
def create_farmer_seminar_request(
    data: SeminarRequestCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Farmer requests a field visit or training workshop from university faculty/students."""
    req = SeminarRequest(
        farmer_id=current_user.id,
        institution_id=data.institution_id,
        topic=data.topic,
        preferred_date=data.preferred_date,
        description=data.description,
        village_district=data.village_district,
        status="pending",
    )
    db.add(req)
    db.commit()
    db.refresh(req)
    return {
        "request_id": req.id,
        "message": "Field workshop request submitted to institution faculty.",
    }


@router.get("/requests")
def list_seminar_requests(
    db: Session = Depends(get_db),
):
    return db.query(SeminarRequest).order_by(SeminarRequest.created_at.desc()).all()
