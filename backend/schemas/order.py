from datetime import datetime
from pydantic import BaseModel, Field


class CartItemAdd(BaseModel):
    product_id: int
    listing_id: int | None = None
    quantity: float = Field(gt=0)
    unit_price: float = Field(gt=0)


class CartItemResponse(BaseModel):
    id: int
    product_id: int
    listing_id: int | None = None
    quantity: float
    unit_price: float

    class Config:
        from_attributes = True


class CartResponse(BaseModel):
    id: int
    user_id: int
    items: list[CartItemResponse]
    total_amount: float = 0.0

    class Config:
        from_attributes = True


class OrderItemCreate(BaseModel):
    product_id: int
    listing_id: int | None = None
    seller_id: int
    quantity: float = Field(gt=0)
    unit_price: float = Field(gt=0)


class OrderCreate(BaseModel):
    shipping_address: str = Field(min_length=5, max_length=255)
    shipping_city: str | None = None
    shipping_state: str | None = None
    shipping_pincode: str | None = None
    notes: str | None = None
    items: list[OrderItemCreate] | None = None  # if None, checkout from active cart


class OrderItemResponse(BaseModel):
    id: int
    product_id: int
    listing_id: int | None = None
    seller_id: int
    quantity: float
    unit_price: float
    total_price: float

    class Config:
        from_attributes = True


class OrderResponse(BaseModel):
    id: int
    buyer_id: int
    total_amount: float
    status: str
    shipping_address: str
    shipping_city: str | None = None
    shipping_state: str | None = None
    shipping_pincode: str | None = None
    notes: str | None = None
    created_at: datetime
    items: list[OrderItemResponse]

    class Config:
        from_attributes = True
