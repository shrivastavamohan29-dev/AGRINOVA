from datetime import datetime
from sqlalchemy import Integer, String, ForeignKey, DateTime, Boolean, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class Seminar(Base):
    __tablename__ = "seminars"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    institution_id: Mapped[int] = mapped_column(ForeignKey("institutions.id"), nullable=False)
    organizer_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    topic: Mapped[str] = mapped_column(String(150), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    speaker_name: Mapped[str] = mapped_column(String(100), nullable=False)
    date: Mapped[str] = mapped_column(String(50), nullable=False)
    time: Mapped[str] = mapped_column(String(50), nullable=False)
    venue: Mapped[str] = mapped_column(String(200), default="Online / AgriNexa Hall", nullable=False)
    max_participants: Mapped[int] = mapped_column(Integer, default=100, nullable=False)
    status: Mapped[str] = mapped_column(
        String(50),
        default="scheduled",
        nullable=False
    )  # scheduled, ongoing, completed, cancelled
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    institution = relationship("Institution", back_populates="seminars")
    organizer = relationship("User")
    participants = relationship("SeminarParticipant", back_populates="seminar", cascade="all, delete-orphan")
    attendance = relationship("SeminarAttendance", back_populates="seminar", cascade="all, delete-orphan")
    feedback = relationship("SeminarFeedback", back_populates="seminar", cascade="all, delete-orphan")
    certificates = relationship("Certificate", back_populates="seminar", cascade="all, delete-orphan")
