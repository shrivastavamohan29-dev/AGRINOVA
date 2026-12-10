from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from database import get_db
from models.order import Order, OrderItem
from models.cart import Cart, CartItem
from models.product import Product
from models.user import User
from schemas.order import OrderCreate, OrderResponse, OrderItemResponse
from services.order_service import reserve_inventory, transition_order_status
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
)


@router.post("/", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(
    data: OrderCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    items_to_process = []

    if data.items and len(data.items) > 0:
        for item_data in data.items:
            product = db.query(Product).filter(Product.id == item_data.product_id).first()
            if not product:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Product {item_data.product_id} not found",
                )
            items_to_process.append({
                "product_id": item_data.product_id,
                "listing_id": item_data.listing_id,
                "seller_id": product.seller_id,
                "quantity": item_data.quantity,
                "unit_price": item_data.unit_price,
            })
    else:
        # Checkout from cart
        cart = db.query(Cart).filter(Cart.user_id == current_user.id).first()
        if not cart or not cart.items:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Your cart is empty. Add items or provide items in request body.",
            )
        for citem in cart.items:
            product = db.query(Product).filter(Product.id == citem.product_id).first()
            if product:
                items_to_process.append({
                    "product_id": citem.product_id,
                    "listing_id": citem.listing_id,
                    "seller_id": product.seller_id,
                    "quantity": citem.quantity,
                    "unit_price": citem.unit_price,
                })

    # Validate stock & reserve inventory
    for item in items_to_process:
        reserve_inventory(db, item["product_id"], item["quantity"])

    total_amount = sum(item["quantity"] * item["unit_price"] for item in items_to_process)

    order = Order(
        buyer_id=current_user.id,
        total_amount=round(total_amount, 2),
        status="pending",
        shipping_address=data.shipping_address,
        shipping_city=data.shipping_city,
        shipping_state=data.shipping_state,
        shipping_pincode=data.shipping_pincode,
        notes=data.notes,
    )
    db.add(order)
    db.commit()
    db.refresh(order)

    # Create order items
    for item in items_to_process:
        subtotal = round(item["quantity"] * item["unit_price"], 2)
        order_item = OrderItem(
            order_id=order.id,
            product_id=item["product_id"],
            listing_id=item["listing_id"],
            seller_id=item["seller_id"],
            quantity=item["quantity"],
            unit_price=item["unit_price"],
            total_price=subtotal,
        )
        db.add(order_item)

    # If checking out from cart, clear cart items
    if not data.items:
        cart = db.query(Cart).filter(Cart.user_id == current_user.id).first()
        if cart:
            db.query(CartItem).filter(CartItem.cart_id == cart.id).delete()

    db.commit()
    db.refresh(order)
    return order


@router.get("/", response_model=list[OrderResponse])
def get_orders(
    status_filter: str | None = Query(default=None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    query = db.query(Order)
    if current_user.role != "admin":
        query = query.filter(Order.buyer_id == current_user.id)
    if status_filter:
        query = query.filter(Order.status == status_filter)
    return query.order_by(Order.created_at.desc()).all()


@router.get("/seller/my", response_model=list[OrderResponse])
def get_seller_orders(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get all orders that contain items sold by this seller."""
    seller_order_ids = (
        db.query(OrderItem.order_id)
        .filter(OrderItem.seller_id == current_user.id)
        .distinct()
        .subquery()
    )
    return db.query(Order).filter(Order.id.in_(seller_order_ids)).order_by(Order.created_at.desc()).all()


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found",
        )
    # Check permissions: buyer, seller of an item, or admin
    is_seller = any(item.seller_id == current_user.id for item in order.items)
    if order.buyer_id != current_user.id and not is_seller and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this order",
        )
    return order


@router.put("/{order_id}/status", response_model=OrderResponse)
def update_order_status(
    order_id: int,
    new_status: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found",
        )
    is_seller = any(item.seller_id == current_user.id for item in order.items)
    if order.buyer_id != current_user.id and not is_seller and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this order",
        )

    return transition_order_status(db, order, new_status)
