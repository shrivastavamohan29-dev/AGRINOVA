from datetime import datetime
from sqlalchemy import Integer, String, ForeignKey, DateTime, Boolean, Text, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class GovernmentScheme(Base):
    __tablename__ = "government_schemes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    code: Mapped[str | None] = mapped_column(String(50), unique=True, nullable=True)
    ministry_department: Mapped[str | None] = mapped_column(String(200), nullable=True)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    official_website: Mapped[str | None] = mapped_column(String(255), nullable=True)
    eligibility_criteria: Mapped[str | None] = mapped_column(Text, nullable=True)
    benefits: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)


class SchemeVerificationLog(Base):
    __tablename__ = "scheme_verification_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    scheme_name: Mapped[str] = mapped_column(String(200), nullable=False)
    submitted_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    submitted_url: Mapped[str | None] = mapped_column(String(255), nullable=True)
    status: Mapped[str] = mapped_column(
        String(50),
        default="NEEDS_VERIFICATION",
        nullable=False
    )  # VERIFIED, NEEDS_VERIFICATION, HIGH_RISK
    trust_score: Mapped[float] = mapped_column(Float, default=50.0, nullable=False)
    risk_indicators: Mapped[str | None] = mapped_column(Text, nullable=True)
    recommendation: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User")
