from datetime import datetime
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models.order import Order, OrderItem
from models.inventory import Inventory
from models.product_listing import ProductListing
from models.product import Product
from models.alert import Alert


VALID_TRANSITIONS = {
    "pending": ["confirmed", "cancelled"],
    "confirmed": ["processing", "cancelled"],
    "processing": ["shipped", "cancelled"],
    "shipped": ["delivered", "cancelled"],
    "delivered": [],
    "cancelled": [],
}


def reserve_inventory(db: Session, product_id: int, quantity: float):
    inv = db.query(Inventory).filter(Inventory.product_id == product_id).first()
    if inv:
        if inv.quantity < quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient inventory available for product ID {product_id}. Available: {inv.quantity}",
            )
        inv.reserved_quantity += quantity


def commit_inventory_deduction(db: Session, product_id: int, quantity: float):
    inv = db.query(Inventory).filter(Inventory.product_id == product_id).first()
    if inv:
        inv.quantity = max(0.0, inv.quantity - quantity)
        inv.reserved_quantity = max(0.0, inv.reserved_quantity - quantity)


def release_reserved_inventory(db: Session, product_id: int, quantity: float):
    inv = db.query(Inventory).filter(Inventory.product_id == product_id).first()
    if inv:
        inv.reserved_quantity = max(0.0, inv.reserved_quantity - quantity)


def transition_order_status(db: Session, order: Order, new_status: str):
    allowed = VALID_TRANSITIONS.get(order.status, [])
    if new_status not in allowed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot transition order from {order.status} to {new_status}",
        )

    old_status = order.status
    order.status = new_status
    order.updated_at = datetime.utcnow()

    # If confirmed, deduct actual inventory
    if new_status == "confirmed":
        for item in order.items:
            commit_inventory_deduction(db, item.product_id, item.quantity)
            # Check for low inventory warning
            inv = db.query(Inventory).filter(Inventory.product_id == item.product_id).first()
            if inv and inv.quantity <= inv.minimum_stock:
                db.add(Alert(
                    user_id=item.seller_id,
                    title="Low Stock Warning",
                    message=f"Stock for product ID {item.product_id} is low ({inv.quantity} left).",
                    alert_type="inventory_low",
                    severity="warning",
                ))

    # If cancelled, release inventory if it was reserved
    elif new_status == "cancelled" and old_status in ["pending", "confirmed"]:
        for item in order.items:
            release_reserved_inventory(db, item.product_id, item.quantity)

    db.commit()
    db.refresh(order)
    return order
