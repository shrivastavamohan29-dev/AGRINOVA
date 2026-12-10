from datetime import datetime
from sqlalchemy import Integer, String, Float, ForeignKey, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class Match(Base):
    __tablename__ = "matches"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    demand_id: Mapped[int] = mapped_column(ForeignKey("demand_requests.id"), nullable=False)
    listing_id: Mapped[int | None] = mapped_column(ForeignKey("product_listings.id"), nullable=True)
    seller_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    buyer_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    match_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    factors: Mapped[str | None] = mapped_column(Text, nullable=True)  # JSON breakdown
    status: Mapped[str] = mapped_column(String(50), default="suggested", nullable=False)  # suggested, accepted, rejected
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    demand = relationship("DemandRequest", backref="matches")
    listing = relationship("ProductListing", backref="matches")
    seller = relationship("User", foreign_keys=[seller_id])
    buyer = relationship("User", foreign_keys=[buyer_id])
