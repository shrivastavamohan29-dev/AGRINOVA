from datetime import datetime
from sqlalchemy import Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), unique=True, nullable=False)
    institution_id: Mapped[int] = mapped_column(ForeignKey("institutions.id"), nullable=False)
    enrollment_number: Mapped[str | None] = mapped_column(String(50), nullable=True)
    course_name: Mapped[str] = mapped_column(String(100), default="B.Sc Agriculture", nullable=False)
    year_of_study: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    specialization: Mapped[str | None] = mapped_column(String(100), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User", backref="student_profile")
    institution = relationship("Institution", back_populates="students")
