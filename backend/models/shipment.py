from datetime import datetime
from sqlalchemy import Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class Shipment(Base):
    __tablename__ = "shipments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"), unique=True, nullable=False)
    tracking_number: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    carrier_name: Mapped[str | None] = mapped_column(String(100), default="AgriNexa Logistics", nullable=True)
    status: Mapped[str] = mapped_column(
        String(50),
        default="pickup",
        nullable=False
    )  # pickup, in_transit, out_for_delivery, delivered, cancelled
    origin_address: Mapped[str] = mapped_column(String(255), nullable=False)
    destination_address: Mapped[str] = mapped_column(String(255), nullable=False)
    estimated_delivery: Mapped[str | None] = mapped_column(String(50), nullable=True)
    actual_delivery: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    order = relationship("Order", back_populates="shipment")
    routes = relationship("Route", back_populates="shipment", cascade="all, delete-orphan")
