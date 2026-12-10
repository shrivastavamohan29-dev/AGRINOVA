from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import get_db
from models.buyer import BuyerProfile
from models.user import User
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/buyers",
    tags=["Buyer Profiles"],
)


class BuyerProfileInput(BaseModel):
    company_name: str | None = None
    business_type: str | None = "wholesaler"
    gst_number: str | None = None
    city: str | None = None
    state: str | None = None
    address: str | None = None


class BuyerProfileResponse(BaseModel):
    id: int
    user_id: int
    company_name: str | None = None
    business_type: str | None = None
    gst_number: str | None = None
    city: str | None = None
    state: str | None = None
    address: str | None = None

    class Config:
        from_attributes = True


@router.post("/profile", response_model=BuyerProfileResponse)
def save_buyer_profile(
    data: BuyerProfileInput,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(BuyerProfile).filter(BuyerProfile.user_id == current_user.id).first()
    if profile:
        for field, val in data.model_dump().items():
            setattr(profile, field, val)
    else:
        profile = BuyerProfile(user_id=current_user.id, **data.model_dump())
        db.add(profile)

    db.commit()
    db.refresh(profile)
    return profile


@router.get("/profile", response_model=BuyerProfileResponse)
def get_my_buyer_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(BuyerProfile).filter(BuyerProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Buyer profile not found")
    return profile
