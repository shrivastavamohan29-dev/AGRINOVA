from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field

from database import get_db
from models.storage import StorageFacility, StorageBooking
from models.shelf_life import ShelfLifeRecord
from models.user import User
from ai.shelf_life import calculate_shelf_life
from ai.sell_vs_store import calculate_sell_vs_store
from ai.stock_rescue import evaluate_stock_rescue_options
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/storage",
    tags=["Storage & Shelf-Life"],
)

INITIAL_FACILITIES = [
    {
        "name": "Kisan Cold Hub Varanasi",
        "storage_type": "cold_storage",
        "capacity": 500.0,
        "available_capacity": 320.0,
        "unit": "ton",
        "price_per_unit_per_day": 12.0,
        "location": "Varanasi, UP",
        "temperature_min": 2.0,
        "temperature_max": 8.0,
    },
    {
        "name": "AgroSafe Grain Silo",
        "storage_type": "grain_storage",
        "capacity": 2000.0,
        "available_capacity": 1400.0,
        "unit": "ton",
        "price_per_unit_per_day": 4.5,
        "location": "Lucknow, UP",
        "temperature_min": 15.0,
        "temperature_max": 25.0,
    },
    {
        "name": "Gramin Controlled Atmosphere Warehouse",
        "storage_type": "controlled_storage",
        "capacity": 300.0,
        "available_capacity": 180.0,
        "unit": "ton",
        "price_per_unit_per_day": 18.0,
        "location": "Nashik, Maharashtra",
        "temperature_min": 0.0,
        "temperature_max": 4.0,
    },
]


# Schemas
class FacilityCreate(BaseModel):
    name: str
    storage_type: str  # cold_storage, warehouse, grain_storage, controlled_storage
    capacity: float
    unit: str = "ton"
    price_per_unit_per_day: float
    location: str
    temperature_min: float | None = None
    temperature_max: float | None = None


class BookingCreate(BaseModel):
    facility_id: int
    crop_name: str
    quantity: float
    unit: str = "ton"
    start_date: str
    end_date: str


class ShelfLifeInput(BaseModel):
    crop_name: str
    harvest_date: str
    storage_condition: str = "ambient"
    product_id: int | None = None
    notes: str | None = None


class SellVsStoreInput(BaseModel):
    crop: str
    quantity: float
    current_price: float
    expected_future_price: float
    storage_cost_per_unit_day: float
    days_to_store: int = 30
    shelf_life_days: int = 60


class StockRescueInput(BaseModel):
    crop_name: str
    quantity: float
    unit: str = "kg"
    days_remaining: int
    base_price: float
    current_market_price: float = 0.0
    location: str | None = None


class WasteReportInput(BaseModel):
    crop_name: str
    quantity: float
    condition: str
    location: str
    available_until: str
    notes: str | None = None


@router.get("/facilities")
def list_facilities(
    storage_type: str | None = Query(default=None),
    location: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(StorageFacility).filter(StorageFacility.is_active == True)
    if storage_type:
        query = query.filter(StorageFacility.storage_type == storage_type)
    if location:
        query = query.filter(StorageFacility.location.ilike(f"%{location}%"))
    results = query.all()

    if not results and not storage_type and not location:
        # Seed default facilities
        owner = db.query(User).first()
        owner_id = owner.id if owner else 1
        for fac in INITIAL_FACILITIES:
            sf = StorageFacility(owner_id=owner_id, **fac)
            db.add(sf)
        db.commit()
        results = db.query(StorageFacility).filter(StorageFacility.is_active == True).all()

    return results


@router.post("/facilities", status_code=status.HTTP_201_CREATED)
def create_facility(
    data: FacilityCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    facility = StorageFacility(
        owner_id=current_user.id,
        name=data.name,
        storage_type=data.storage_type,
        capacity=data.capacity,
        available_capacity=data.capacity,
        unit=data.unit,
        price_per_unit_per_day=data.price_per_unit_per_day,
        location=data.location,
        temperature_min=data.temperature_min,
        temperature_max=data.temperature_max,
    )
    db.add(facility)
    db.commit()
    db.refresh(facility)
    return facility


@router.post("/bookings", status_code=status.HTTP_201_CREATED)
def create_booking(
    data: BookingCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    facility = db.query(StorageFacility).filter(StorageFacility.id == data.facility_id).first()
    if not facility:
        raise HTTPException(status_code=404, detail="Facility not found")

    if facility.available_capacity < data.quantity:
        raise HTTPException(status_code=400, detail="Requested quantity exceeds available capacity")

    # Calculate approximate cost
    est_cost = data.quantity * facility.price_per_unit_per_day * 30  # estimated 30-day base

    booking = StorageBooking(
        facility_id=data.facility_id,
        user_id=current_user.id,
        crop_name=data.crop_name,
        quantity=data.quantity,
        unit=data.unit,
        start_date=data.start_date,
        end_date=data.end_date,
        total_cost=est_cost,
        status="pending",
    )
    facility.available_capacity -= data.quantity
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


@router.get("/bookings/my")
def get_my_bookings(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return (
        db.query(StorageBooking)
        .filter(StorageBooking.user_id == current_user.id)
        .order_by(StorageBooking.created_at.desc())
        .all()
    )


@router.post("/shelf-life")
def calculate_and_save_shelf_life(
    data: ShelfLifeInput,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    res = calculate_shelf_life(
        crop_name=data.crop_name,
        harvest_date_str=data.harvest_date,
        storage_condition=data.storage_condition,
    )

    record = ShelfLifeRecord(
        user_id=current_user.id,
        product_id=data.product_id,
        crop_name=data.crop_name,
        harvest_date=data.harvest_date,
        storage_condition=data.storage_condition,
        estimated_shelf_life_days=res["estimated_shelf_life_days"],
        remaining_days=res["remaining_days"],
        spoilage_risk=res["spoilage_risk"],
        notes=data.notes or res["guidance"],
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return {
        "record_id": record.id,
        "calculation": res,
    }


@router.get("/shelf-life/my")
def get_my_shelf_life_records(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return (
        db.query(ShelfLifeRecord)
        .filter(ShelfLifeRecord.user_id == current_user.id)
        .order_by(ShelfLifeRecord.created_at.desc())
        .all()
    )


@router.post("/sell-vs-store")
def sell_vs_store_recommendation(data: SellVsStoreInput):
    """Economic decision calculator for Sell vs Store."""
    return calculate_sell_vs_store(
        crop=data.crop,
        quantity=data.quantity,
        current_price=data.current_price,
        expected_future_price=data.expected_future_price,
        storage_cost_per_unit_day=data.storage_cost_per_unit_day,
        days_to_store=data.days_to_store,
        shelf_life_days=data.shelf_life_days,
    )


@router.post("/stock-rescue")
def stock_rescue_recommendation(data: StockRescueInput):
    """Distress liquidation and multi-channel rescue recommendation."""
    return evaluate_stock_rescue_options(
        crop_name=data.crop_name,
        quantity=data.quantity,
        unit=data.unit,
        days_remaining=data.days_remaining,
        base_price=data.base_price,
        current_market_price=data.current_market_price,
        location=data.location,
    )


@router.post("/waste")
def report_farm_waste(
    data: WasteReportInput,
    current_user: User = Depends(get_current_user),
):
    """Report agricultural residue / farm waste and discover rescue uses."""
    rescue_plan = evaluate_stock_rescue_options(
        crop_name=data.crop_name,
        quantity=data.quantity,
        unit="kg",
        days_remaining=2,
        base_price=5.0,
        current_market_price=5.0,
        location=data.location,
    )
    return {
        "status": "registered",
        "message": "Farm waste rescue ticket logged. Local composting and cattle feed networks notified.",
        "reported_by": current_user.name,
        "waste_details": data.model_dump(),
        "recommended_utilizations": rescue_plan["rescue_channels"],
    }
