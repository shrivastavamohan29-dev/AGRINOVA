from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    description: str | None = None
    category_id: int
    product_type: str = "produce"  # produce, seeds, fertilizers, pesticides, equipment, livestock, services, waste
    unit: str = "kg"
    base_price: float = Field(default=0.0, ge=0)


class ProductUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    category_id: int | None = None
    product_type: str | None = None
    unit: str | None = None
    base_price: float | None = None
    is_active: bool | None = None


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    category_id: int
    seller_id: int
    product_type: str
    unit: str
    base_price: float
    is_active: bool

    class Config:
        from_attributes = True