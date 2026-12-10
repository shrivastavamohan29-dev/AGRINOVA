from pydantic import BaseModel, Field


class CartItemCreate(BaseModel):
    listing_id: int
    quantity: float = Field(default=1, gt=0)


class CartItemUpdate(BaseModel):
    quantity: float = Field(gt=0)


class CartItemResponse(BaseModel):
    id: int
    listing_id: int
    quantity: float

    product_name: str | None = None
    price: float | None = None
    location: str | None = None
    seller_name: str | None = None

    total_price: float = 0

    class Config:
        from_attributes = True