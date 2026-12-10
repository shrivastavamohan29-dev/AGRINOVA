from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from database import get_db
from models.scheme import GovernmentScheme, SchemeVerificationLog
from models.user import User
from schemas.scheme import SchemeVerifyInput, SchemeResponse, SchemeVerificationResponse
from services.scheme_verification_service import seed_government_schemes_if_needed, verify_scheme
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/schemes",
    tags=["Government Schemes & Scheme Guard"],
)


@router.get("/", response_model=list[SchemeResponse])
def get_official_schemes(
    search: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    seed_government_schemes_if_needed(db)
    query = db.query(GovernmentScheme).filter(GovernmentScheme.is_active == True)
    if search:
        query = query.filter(
            (GovernmentScheme.name.ilike(f"%{search}%")) |
            (GovernmentScheme.description.ilike(f"%{search}%"))
        )
    return query.all()


@router.post("/verify")
def check_scheme_guard(
    data: SchemeVerifyInput,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """AgriNexa Scheme Guard anti-fraud verification."""
    result = verify_scheme(
        db=db,
        user_id=current_user.id,
        scheme_name=data.scheme_name,
        submitted_text=data.submitted_text,
        submitted_url=data.submitted_url,
    )
    return result


@router.get("/verifications/my")
def get_my_verification_logs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return (
        db.query(SchemeVerificationLog)
        .filter(SchemeVerificationLog.user_id == current_user.id)
        .order_by(SchemeVerificationLog.created_at.desc())
        .all()
    )


@router.get("/{scheme_id}", response_model=SchemeResponse)
def get_scheme_detail(
    scheme_id: int,
    db: Session = Depends(get_db),
):
    scheme = db.query(GovernmentScheme).filter(GovernmentScheme.id == scheme_id).first()
    if not scheme:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scheme not found",
        )
    return scheme
