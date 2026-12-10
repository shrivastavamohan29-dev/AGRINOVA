from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models.shipment import Shipment
from models.route import Route
from models.order import Order
from schemas.shipment import (
    ShipmentResponse,
    ShipmentCreate,
    ShipmentUpdate,
    RouteCreate,
    RouteResponse,
)
from services.shipment_service import create_order_shipment, update_shipment_checkpoint
from utils.dependencies import get_current_user
from models.user import User

router = APIRouter(
    prefix="/shipments",
    tags=["Logistics & Shipments"],
)


@router.get("/track/{tracking_number}", response_model=ShipmentResponse)
def track_shipment(
    tracking_number: str,
    db: Session = Depends(get_db),
):
    shipment = db.query(Shipment).filter(Shipment.tracking_number == tracking_number).first()
    if not shipment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shipment with this tracking number not found",
        )
    return shipment


@router.get("/order/{order_id}", response_model=ShipmentResponse)
def get_shipment_by_order(
    order_id: int,
    db: Session = Depends(get_db),
):
    shipment = db.query(Shipment).filter(Shipment.order_id == order_id).first()
    if not shipment:
        # If order exists and is confirmed, create shipment on demand
        order = db.query(Order).filter(Order.id == order_id).first()
        if order:
            shipment = create_order_shipment(db, order_id)
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found",
            )
    return shipment


@router.post("/{shipment_id}/checkpoint", response_model=ShipmentResponse)
def add_checkpoint(
    shipment_id: int,
    data: RouteCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    shipment = db.query(Shipment).filter(Shipment.id == shipment_id).first()
    if not shipment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shipment not found",
        )

    return update_shipment_checkpoint(
        db=db,
        shipment_id=shipment_id,
        new_status=shipment.status,
        waypoint_name=data.waypoint_name,
        notes=data.notes,
    )


@router.put("/{shipment_id}/status", response_model=ShipmentResponse)
def update_status(
    shipment_id: int,
    data: ShipmentUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    shipment = db.query(Shipment).filter(Shipment.id == shipment_id).first()
    if not shipment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shipment not found",
        )

    if data.status:
        update_shipment_checkpoint(
            db=db,
            shipment_id=shipment_id,
            new_status=data.status,
            waypoint_name=f"Status changed to {data.status}",
            notes=f"Updated by user {current_user.name}",
        )

    db.refresh(shipment)
    return shipment
