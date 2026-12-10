from datetime import datetime
from sqlalchemy import Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class SeminarParticipant(Base):
    __tablename__ = "seminar_participants"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    seminar_id: Mapped[int] = mapped_column(ForeignKey("seminars.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    registration_status: Mapped[str] = mapped_column(
        String(50),
        default="registered",
        nullable=False
    )  # registered, attended, cancelled
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    seminar = relationship("Seminar", back_populates="participants")
    user = relationship("User")
