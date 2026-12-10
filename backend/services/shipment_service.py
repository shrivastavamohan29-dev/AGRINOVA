import uuid
from datetime import datetime
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models.shipment import Shipment
from models.route import Route
from models.order import Order
from services.order_service import transition_order_status


def create_order_shipment(
    db: Session,
    order_id: int,
    carrier_name: str = "AgriNexa Logistics",
    origin_address: str | None = None,
    destination_address: str | None = None,
    estimated_delivery: str | None = "2-4 Business Days",
) -> Shipment:
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found",
        )

    existing = db.query(Shipment).filter(Shipment.order_id == order_id).first()
    if existing:
        return existing

    origin = origin_address or "Local Farmer Hub / Mandi"
    destination = destination_address or f"{order.shipping_address}, {order.shipping_city or ''}"
    tracking_num = f"AGX-{uuid.uuid4().hex[:8].upper()}"

    shipment = Shipment(
        order_id=order_id,
        tracking_number=tracking_num,
        carrier_name=carrier_name,
        status="pickup",
        origin_address=origin,
        destination_address=destination,
        estimated_delivery=estimated_delivery,
    )
    db.add(shipment)
    db.commit()
    db.refresh(shipment)

    # Add initial route checkpoint
    route = Route(
        shipment_id=shipment.id,
        waypoint_name=f"Pickup Scheduled at {origin}",
        status="reached",
        timestamp=datetime.utcnow(),
        notes="Order package ready for pickup from farm/hub.",
    )
    db.add(route)
    db.commit()

    return shipment


def update_shipment_checkpoint(
    db: Session,
    shipment_id: int,
    new_status: str,
    waypoint_name: str | None = None,
    notes: str | None = None,
) -> Shipment:
    shipment = db.query(Shipment).filter(Shipment.id == shipment_id).first()
    if not shipment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shipment not found",
        )

    shipment.status = new_status
    shipment.updated_at = datetime.utcnow()

    if new_status == "delivered":
        shipment.actual_delivery = datetime.utcnow()
        # Also update associated order
        order = db.query(Order).filter(Order.id == shipment.order_id).first()
        if order and order.status != "delivered":
            order.status = "delivered"

    if waypoint_name:
        route = Route(
            shipment_id=shipment.id,
            waypoint_name=waypoint_name,
            status="reached",
            timestamp=datetime.utcnow(),
            notes=notes,
        )
        db.add(route)

    db.commit()
    db.refresh(shipment)
    return shipment
