from sqlalchemy.orm import Session
from models.student import StudentProfile
from models.faculty import FacultyProfile
from schemas.student import StudentProfileCreate, FacultyProfileCreate


def register_or_update_student(db: Session, user_id: int, data: StudentProfileCreate) -> StudentProfile:
    existing = db.query(StudentProfile).filter(StudentProfile.user_id == user_id).first()
    if existing:
        existing.institution_id = data.institution_id
        existing.enrollment_number = data.enrollment_number
        existing.course_name = data.course_name
        existing.year_of_study = data.year_of_study
        existing.specialization = data.specialization
        profile = existing
    else:
        profile = StudentProfile(
            user_id=user_id,
            institution_id=data.institution_id,
            enrollment_number=data.enrollment_number,
            course_name=data.course_name,
            year_of_study=data.year_of_study,
            specialization=data.specialization,
        )
        db.add(profile)

    db.commit()
    db.refresh(profile)
    return profile


def register_or_update_faculty(db: Session, user_id: int, data: FacultyProfileCreate) -> FacultyProfile:
    existing = db.query(FacultyProfile).filter(FacultyProfile.user_id == user_id).first()
    if existing:
        existing.institution_id = data.institution_id
        existing.department = data.department
        existing.designation = data.designation
        existing.qualification = data.qualification
        profile = existing
    else:
        profile = FacultyProfile(
            user_id=user_id,
            institution_id=data.institution_id,
            department=data.department,
            designation=data.designation,
            qualification=data.qualification,
        )
        db.add(profile)

    db.commit()
    db.refresh(profile)
    return profile
