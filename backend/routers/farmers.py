from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.farmer import FarmerProfile
from models.user import User
from schemas.farmer import (
    FarmerProfileCreate,
    FarmerProfileResponse,
)
from utils.dependencies import get_current_user


router = APIRouter(
    prefix="/farmers",
    tags=["Farmers"],
)


@router.post(
    "/profile",
    response_model=FarmerProfileResponse,
)
def create_farmer_profile(
    profile_data: FarmerProfileCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != "farmer":
        raise HTTPException(
            status_code=403,
            detail="Only farmers can create a farmer profile",
        )

    existing_profile = (
        db.query(FarmerProfile)
        .filter(FarmerProfile.user_id == current_user.id)
        .first()
    )

    if existing_profile:
        raise HTTPException(
            status_code=400,
            detail="Farmer profile already exists",
        )

    profile = FarmerProfile(
        user_id=current_user.id,
        farm_name=profile_data.farm_name,
        village=profile_data.village,
        district=profile_data.district,
        state=profile_data.state,
        land_area=profile_data.land_area,
        primary_crop=profile_data.primary_crop,
        farming_type=profile_data.farming_type,
    )

    db.add(profile)
    db.commit()
    db.refresh(profile)

    return profile


@router.get(
    "/profile",
    response_model=FarmerProfileResponse,
)
def get_farmer_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = (
        db.query(FarmerProfile)
        .filter(FarmerProfile.user_id == current_user.id)
        .first()
    )

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Farmer profile not found",
        )

    return profile