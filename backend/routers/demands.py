from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from database import get_db
from models.demand import DemandRequest
from models.user import User
from schemas.demand import DemandCreate, DemandUpdate, DemandResponse
from services.matching_service import find_matches_for_demand
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/demands",
    tags=["Buyer Demands"],
)


@router.post("/", response_model=DemandResponse, status_code=status.HTTP_201_CREATED)
def create_demand(
    data: DemandCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    demand = DemandRequest(
        buyer_id=current_user.id,
        commodity=data.commodity,
        quantity=data.quantity,
        unit=data.unit,
        budget=data.budget,
        location=data.location,
        required_date=data.required_date,
        description=data.description,
        status="open",
    )
    db.add(demand)
    db.commit()
    db.refresh(demand)
    return demand


@router.get("/", response_model=list[DemandResponse])
def get_demands(
    commodity: str | None = Query(default=None),
    location: str | None = Query(default=None),
    status_filter: str | None = Query(default="open"),
    db: Session = Depends(get_db),
):
    query = db.query(DemandRequest)
    if status_filter:
        query = query.filter(DemandRequest.status == status_filter)
    if commodity:
        query = query.filter(DemandRequest.commodity.ilike(f"%{commodity}%"))
    if location:
        query = query.filter(DemandRequest.location.ilike(f"%{location}%"))
    return query.order_by(DemandRequest.created_at.desc()).all()


@router.get("/my", response_model=list[DemandResponse])
def get_my_demands(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return (
        db.query(DemandRequest)
        .filter(DemandRequest.buyer_id == current_user.id)
        .order_by(DemandRequest.created_at.desc())
        .all()
    )


@router.get("/{demand_id}", response_model=DemandResponse)
def get_demand(
    demand_id: int,
    db: Session = Depends(get_db),
):
    demand = db.query(DemandRequest).filter(DemandRequest.id == demand_id).first()
    if not demand:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Demand request not found",
        )
    return demand


@router.put("/{demand_id}", response_model=DemandResponse)
def update_demand(
    demand_id: int,
    data: DemandUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    demand = db.query(DemandRequest).filter(DemandRequest.id == demand_id).first()
    if not demand:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Demand request not found",
        )
    if demand.buyer_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to edit this demand request",
        )

    for field, val in data.model_dump(exclude_unset=True).items():
        setattr(demand, field, val)

    db.commit()
    db.refresh(demand)
    return demand


@router.delete("/{demand_id}")
def cancel_demand(
    demand_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    demand = db.query(DemandRequest).filter(DemandRequest.id == demand_id).first()
    if not demand:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Demand request not found",
        )
    if demand.buyer_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to cancel this demand request",
        )

    demand.status = "cancelled"
    db.commit()
    return {"message": "Demand request cancelled successfully"}


@router.get("/{demand_id}/matches")
def get_matches_for_demand_endpoint(
    demand_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    matches = find_matches_for_demand(demand_id, db)
    return {
        "demand_id": demand_id,
        "count": len(matches),
        "matches": matches,
    }
