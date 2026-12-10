from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models.payment import Payment
from models.order import Order
from models.user import User
from schemas.payment import PaymentCreate, PaymentVerify, PaymentResponse
from services.payment_service import initiate_payment, verify_and_complete_payment
from services.shipment_service import create_order_shipment
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/payments",
    tags=["Payments"],
)


@router.post("/create", response_model=PaymentResponse)
def create_payment(
    data: PaymentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    payment = initiate_payment(
        db=db,
        order_id=data.order_id,
        user_id=current_user.id,
        method=data.payment_method,
    )
    return payment


@router.post("/verify", response_model=PaymentResponse)
def verify_payment_endpoint(
    data: PaymentVerify,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    payment = verify_and_complete_payment(
        db=db,
        payment_id=data.payment_id,
        transaction_id=data.transaction_id,
    )

    # Automatically trigger shipment upon successful payment confirmation
    if payment.status == "completed":
        create_order_shipment(db=db, order_id=payment.order_id)

    return payment


@router.get("/order/{order_id}", response_model=PaymentResponse)
def get_payment_for_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    payment = db.query(Payment).filter(Payment.order_id == order_id).first()
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found for this order",
        )
    return payment
