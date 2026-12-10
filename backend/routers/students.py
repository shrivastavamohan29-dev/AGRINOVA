from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models.student import StudentProfile
from models.faculty import FacultyProfile
from models.user import User
from schemas.student import (
    StudentProfileCreate,
    StudentProfileResponse,
    FacultyProfileCreate,
    FacultyProfileResponse,
)
from services.student_service import register_or_update_student, register_or_update_faculty
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/students",
    tags=["Students & Faculty"],
)


@router.post("/profile", response_model=StudentProfileResponse)
def save_student_profile(
    data: StudentProfileCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = register_or_update_student(db, current_user.id, data)
    return profile


@router.get("/profile/my", response_model=StudentProfileResponse)
def get_my_student_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Student profile not found")
    return profile


@router.post("/faculty-profile", response_model=FacultyProfileResponse)
def save_faculty_profile(
    data: FacultyProfileCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = register_or_update_faculty(db, current_user.id, data)
    return profile


@router.get("/faculty-profile/my", response_model=FacultyProfileResponse)
def get_my_faculty_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(FacultyProfile).filter(FacultyProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Faculty profile not found")
    return profile
