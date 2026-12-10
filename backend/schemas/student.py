from datetime import datetime
from pydantic import BaseModel, Field


class StudentProfileCreate(BaseModel):
    institution_id: int
    enrollment_number: str | None = None
    course_name: str = "B.Sc Agriculture"
    year_of_study: int = Field(default=1, ge=1, le=5)
    specialization: str | None = None


class StudentProfileResponse(BaseModel):
    id: int
    user_id: int
    institution_id: int
    enrollment_number: str | None = None
    course_name: str
    year_of_study: int
    specialization: str | None = None
    created_at: datetime

    class Config:
        from_attributes = True


class FacultyProfileCreate(BaseModel):
    institution_id: int
    department: str = "Agronomy"
    designation: str = "Assistant Professor"
    qualification: str | None = None


class FacultyProfileResponse(BaseModel):
    id: int
    user_id: int
    institution_id: int
    department: str
    designation: str
    qualification: str | None = None
    created_at: datetime

    class Config:
        from_attributes = True
