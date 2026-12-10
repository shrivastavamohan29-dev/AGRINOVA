from datetime import datetime
from sqlalchemy import Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class ShelfLifeRecord(Base):
    __tablename__ = "shelf_life_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    product_id: Mapped[int | None] = mapped_column(ForeignKey("products.id"), nullable=True)
    crop_name: Mapped[str] = mapped_column(String(100), nullable=False)
    harvest_date: Mapped[str] = mapped_column(String(50), nullable=False)
    storage_condition: Mapped[str] = mapped_column(String(100), default="ambient", nullable=False)
    estimated_shelf_life_days: Mapped[int] = mapped_column(Integer, nullable=False)
    remaining_days: Mapped[int] = mapped_column(Integer, nullable=False)
    spoilage_risk: Mapped[str] = mapped_column(
        String(50),
        default="SAFE",
        nullable=False
    )  # SAFE, WARNING, HIGH RISK
    notes: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User")
    product = relationship("Product")
