from sqlalchemy import Integer, String, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class FarmerProfile(Base):
    __tablename__ = "farmer_profiles"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False,
    )

    farm_name: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    village: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    district: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    state: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    land_area: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    primary_crop: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    farming_type: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )