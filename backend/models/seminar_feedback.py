from datetime import datetime
from sqlalchemy import Integer, String, Float, ForeignKey, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class SeminarFeedback(Base):
    __tablename__ = "seminar_feedback"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    seminar_id: Mapped[int] = mapped_column(ForeignKey("seminars.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=False)  # 1.0 - 5.0
    comments: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    seminar = relationship("Seminar", back_populates="feedback")
    user = relationship("User")
