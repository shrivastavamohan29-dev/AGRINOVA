from pydantic import BaseModel, Field


class ProductListingCreate(BaseModel):
    product_id: int
    price: float = Field(gt=0)
    quantity: float = Field(gt=0)
    location: str | None = None
    listing_type: str = "normal"


class ProductListingUpdate(BaseModel):
    price: float | None = Field(default=None, gt=0)
    quantity: float | None = Field(default=None, gt=0)
    location: str | None = None
    listing_type: str | None = None
    is_active: bool | None = None


class ProductListingResponse(BaseModel):
    id: int
    product_id: int
    seller_id: int
    price: float
    quantity: float
    location: str | None
    listing_type: str
    is_active: bool

    # Frontend display fields
    product_name: str | None = None
    category: str | None = None
    seller_name: str | None = None

    class Config:
        from_attributes = True