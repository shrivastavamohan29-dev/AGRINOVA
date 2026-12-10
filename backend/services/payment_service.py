import uuid
from datetime import datetime
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models.payment import Payment
from models.order import Order
from integrations.payment_api import payment_client
from services.order_service import transition_order_status


def initiate_payment(db: Session, order_id: int, user_id: int, method: str = "mock") -> Payment:
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found",
        )

    # Check if payment already exists
    existing = db.query(Payment).filter(Payment.order_id == order_id).first()
    if existing and existing.status == "completed":
        return existing

    gateway_data = payment_client.create_order(
        amount=order.total_amount,
        currency="INR",
        receipt=f"order_rcpt_{order.id}",
    )

    if not existing:
        payment = Payment(
            order_id=order.id,
            user_id=user_id,
            amount=order.total_amount,
            currency="INR",
            status="pending",
            payment_method=method,
            gateway_order_id=gateway_data.get("order_id"),
            transaction_id=f"TXN-{uuid.uuid4().hex[:10].upper()}",
        )
        db.add(payment)
    else:
        payment = existing
        payment.gateway_order_id = gateway_data.get("order_id")
        payment.payment_method = method

    db.commit()
    db.refresh(payment)
    return payment


def verify_and_complete_payment(
    db: Session,
    payment_id: int,
    transaction_id: str | None = None,
    gateway_payment_id: str | None = None,
) -> Payment:
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found",
        )

    # Verify via gateway
    verified = payment_client.verify_payment(
        payment_id=gateway_payment_id or payment.transaction_id or "mock",
        order_id=payment.gateway_order_id or "mock",
    )

    if verified:
        payment.status = "completed"
        if transaction_id:
            payment.transaction_id = transaction_id
        payment.gateway_payment_id = gateway_payment_id
        db.commit()
        db.refresh(payment)

        # Update order status to confirmed
        order = db.query(Order).filter(Order.id == payment.order_id).first()
        if order and order.status == "pending":
            transition_order_status(db, order, "confirmed")
    else:
        payment.status = "failed"
        db.commit()
        db.refresh(payment)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Payment verification failed",
        )

    return payment
