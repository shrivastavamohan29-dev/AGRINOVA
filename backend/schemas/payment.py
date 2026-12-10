from datetime import datetime
from pydantic import BaseModel, Field


class PaymentCreate(BaseModel):
    order_id: int
    payment_method: str = "mock"  # mock, upi, card, cod


class PaymentVerify(BaseModel):
    payment_id: int
    transaction_id: str | None = None
    status: str = "completed"  # completed, failed


class PaymentResponse(BaseModel):
    id: int
    order_id: int
    user_id: int
    amount: float
    currency: str
    status: str
    payment_method: str
    transaction_id: str | None = None
    created_at: datetime

    class Config:
        from_attributes = True
