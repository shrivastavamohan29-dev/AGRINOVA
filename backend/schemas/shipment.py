from datetime import datetime
from pydantic import BaseModel, Field


class RouteCreate(BaseModel):
    waypoint_name: str
    status: str = "pending"  # pending, reached, passed
    notes: str | None = None


class RouteResponse(BaseModel):
    id: int
    shipment_id: int
    waypoint_name: str
    status: str
    timestamp: datetime
    notes: str | None = None

    class Config:
        from_attributes = True


class ShipmentCreate(BaseModel):
    order_id: int
    carrier_name: str = "AgriNexa Logistics"
    origin_address: str
    destination_address: str
    estimated_delivery: str | None = None


class ShipmentUpdate(BaseModel):
    status: str | None = None  # pickup, in_transit, out_for_delivery, delivered, cancelled
    estimated_delivery: str | None = None


class ShipmentResponse(BaseModel):
    id: int
    order_id: int
    tracking_number: str
    carrier_name: str | None = None
    status: str
    origin_address: str
    destination_address: str
    estimated_delivery: str | None = None
    actual_delivery: datetime | None = None
    created_at: datetime
    routes: list[RouteResponse] = []

    class Config:
        from_attributes = True
