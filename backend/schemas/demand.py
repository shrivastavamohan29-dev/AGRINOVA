from datetime import datetime
from pydantic import BaseModel, Field


class DemandCreate(BaseModel):
    commodity: str = Field(min_length=2, max_length=100)
    quantity: float = Field(gt=0)
    unit: str = "kg"
    budget: float = Field(gt=0)
    location: str = Field(min_length=2, max_length=255)
    required_date: str | None = None
    description: str | None = None


class DemandUpdate(BaseModel):
    commodity: str | None = None
    quantity: float | None = Field(default=None, gt=0)
    unit: str | None = None
    budget: float | None = Field(default=None, gt=0)
    location: str | None = None
    required_date: str | None = None
    description: str | None = None
    status: str | None = None


class DemandResponse(BaseModel):
    id: int
    buyer_id: int
    commodity: str
    quantity: float
    unit: str
    budget: float
    location: str
    required_date: str | None = None
    description: str | None = None
    status: str
    created_at: datetime | None = None

    class Config:
        from_attributes = True
