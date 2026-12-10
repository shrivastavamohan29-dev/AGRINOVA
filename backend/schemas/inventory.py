from pydantic import BaseModel, Field


class InventoryCreate(BaseModel):
    product_id: int
    quantity: float = Field(ge=0)
    minimum_stock: float = Field(default=0, ge=0)


class InventoryUpdate(BaseModel):
    quantity: float | None = Field(default=None, ge=0)
    minimum_stock: float | None = Field(default=None, ge=0)


class InventoryResponse(BaseModel):
    id: int
    product_id: int
    quantity: float
    reserved_quantity: float
    minimum_stock: float

    class Config:
        from_attributes = True