from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models.certificate import Certificate
from models.user import User
from schemas.seminar import CertificateResponse
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/certificates",
    tags=["Certificates & Credentials"],
)


@router.get("/my", response_model=list[CertificateResponse])
def get_my_certificates(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return (
        db.query(Certificate)
        .filter(Certificate.user_id == current_user.id)
        .order_by(Certificate.created_at.desc())
        .all()
    )


@router.get("/verify/{code}", response_model=CertificateResponse)
def verify_certificate(
    code: str,
    db: Session = Depends(get_db),
):
    """Public verification endpoint for seminar completion certificates."""
    cert = db.query(Certificate).filter(Certificate.certificate_code == code).first()
    if not cert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Certificate with specified code was not found or has been revoked.",
        )
    return cert
