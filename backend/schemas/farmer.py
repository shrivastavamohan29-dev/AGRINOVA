from pydantic import BaseModel


class FarmerProfileCreate(BaseModel):
    farm_name: str | None = None
    village: str | None = None
    district: str | None = None
    state: str | None = None
    land_area: float | None = None
    primary_crop: str | None = None
    farming_type: str | None = None


class FarmerProfileResponse(BaseModel):
    id: int
    user_id: int
    farm_name: str | None
    village: str | None
    district: str | None
    state: str | None
    land_area: float | None
    primary_crop: str | None
    farming_type: str | None

    class Config:
        from_attributes = True