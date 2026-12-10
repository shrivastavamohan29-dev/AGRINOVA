from datetime import datetime
from sqlalchemy import Integer, String, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class SeminarAttendance(Base):
    __tablename__ = "seminar_attendance"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    seminar_id: Mapped[int] = mapped_column(ForeignKey("seminars.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    attended: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    marked_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    seminar = relationship("Seminar", back_populates="attendance")
    user = relationship("User")
