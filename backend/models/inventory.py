from sqlalchemy import Integer, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Inventory(Base):
    __tablename__ = "inventory"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"),
        unique=True,
        nullable=False
    )

    quantity: Mapped[float] = mapped_column(
        Float,
        default=0,
        nullable=False
    )

    reserved_quantity: Mapped[float] = mapped_column(
        Float,
        default=0,
        nullable=False
    )

    minimum_stock: Mapped[float] = mapped_column(
        Float,
        default=0,
        nullable=False
    )