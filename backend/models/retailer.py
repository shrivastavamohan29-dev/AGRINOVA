from datetime import datetime
from sqlalchemy import Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class RetailerProfile(Base):
    __tablename__ = "retailer_profiles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), unique=True, nullable=False)
    shop_name: Mapped[str | None] = mapped_column(String(150), nullable=True)
    shop_type: Mapped[str | None] = mapped_column(String(100), nullable=True)  # agri inputs, grocery, seeds/fertilizer
    license_number: Mapped[str | None] = mapped_column(String(100), nullable=True)
    market_name: Mapped[str | None] = mapped_column(String(150), nullable=True)
    city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    state: Mapped[str | None] = mapped_column(String(100), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User", backref="retailer_profile")
