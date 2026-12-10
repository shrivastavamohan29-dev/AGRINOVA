from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.cart import Cart
from models.product import Product
from models.product_listing import ProductListing
from models.user import User
from schemas.cart import (
    CartItemCreate,
    CartItemResponse,
    CartItemUpdate,
)
from utils.dependencies import get_current_user


router = APIRouter(
    prefix="/cart",
    tags=["Cart"],
)


# ============================================================
# HELPER
# ============================================================

def build_cart_item(
    cart_item: Cart,
    db: Session,
) -> CartItemResponse:

    listing = (
        db.query(ProductListing)
        .filter(ProductListing.id == cart_item.listing_id)
        .first()
    )

    if not listing:
        raise HTTPException(
            status_code=404,
            detail="Listing not found",
        )

    product = (
        db.query(Product)
        .filter(Product.id == listing.product_id)
        .first()
    )

    seller = (
        db.query(User)
        .filter(User.id == listing.seller_id)
        .first()
    )

    price = float(listing.price)

    return CartItemResponse(
        id=cart_item.id,
        listing_id=cart_item.listing_id,
        quantity=cart_item.quantity,
        product_name=product.name if product else None,
        price=price,
        location=listing.location,
        seller_name=seller.name if seller else None,
        total_price=price * cart_item.quantity,
    )


# ============================================================
# GET CART
# ============================================================

@router.get(
    "/",
    response_model=list[CartItemResponse],
)
def get_cart(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    cart_items = (
        db.query(Cart)
        .filter(Cart.user_id == current_user.id)
        .order_by(Cart.created_at.desc())
        .all()
    )

    return [
        build_cart_item(item, db)
        for item in cart_items
    ]


# ============================================================
# ADD TO CART
# ============================================================

@router.post(
    "/items",
    response_model=CartItemResponse,
)
def add_to_cart(
    data: CartItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    listing = (
        db.query(ProductListing)
        .filter(
            ProductListing.id == data.listing_id,
            ProductListing.is_active == True,
        )
        .first()
    )

    if not listing:
        raise HTTPException(
            status_code=404,
            detail="Product listing not found or inactive",
        )

    if data.quantity > listing.quantity:
        raise HTTPException(
            status_code=400,
            detail=f"Only {listing.quantity} units are available",
        )

    existing_item = (
        db.query(Cart)
        .filter(
            Cart.user_id == current_user.id,
            Cart.listing_id == data.listing_id,
        )
        .first()
    )

    if existing_item:

        new_quantity = (
            existing_item.quantity + data.quantity
        )

        if new_quantity > listing.quantity:
            raise HTTPException(
                status_code=400,
                detail=f"Only {listing.quantity} units are available",
            )

        existing_item.quantity = new_quantity

        db.commit()
        db.refresh(existing_item)

        return build_cart_item(existing_item, db)

    cart_item = Cart(
        user_id=current_user.id,
        listing_id=data.listing_id,
        quantity=data.quantity,
    )

    db.add(cart_item)
    db.commit()
    db.refresh(cart_item)

    return build_cart_item(cart_item, db)


# ============================================================
# UPDATE CART ITEM
# ============================================================

@router.put(
    "/items/{listing_id}",
    response_model=CartItemResponse,
)
def update_cart_item(
    listing_id: int,
    data: CartItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    cart_item = (
        db.query(Cart)
        .filter(
            Cart.user_id == current_user.id,
            Cart.listing_id == listing_id,
        )
        .first()
    )

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found",
        )

    listing = (
        db.query(ProductListing)
        .filter(ProductListing.id == listing_id)
        .first()
    )

    if not listing:
        raise HTTPException(
            status_code=404,
            detail="Product listing not found",
        )

    if data.quantity > listing.quantity:
        raise HTTPException(
            status_code=400,
            detail=f"Only {listing.quantity} units are available",
        )

    cart_item.quantity = data.quantity

    db.commit()
    db.refresh(cart_item)

    return build_cart_item(cart_item, db)


# ============================================================
# REMOVE CART ITEM
# ============================================================

@router.delete(
    "/items/{listing_id}"
)
def remove_from_cart(
    listing_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    cart_item = (
        db.query(Cart)
        .filter(
            Cart.user_id == current_user.id,
            Cart.listing_id == listing_id,
        )
        .first()
    )

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found",
        )

    db.delete(cart_item)
    db.commit()

    return {
        "message": "Item removed from cart"
    }


# ============================================================
# CLEAR CART
# ============================================================

@router.delete("/")
def clear_cart(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    cart_items = (
        db.query(Cart)
        .filter(Cart.user_id == current_user.id)
        .all()
    )

    for item in cart_items:
        db.delete(item)

    db.commit()

    return {
        "message": "Cart cleared successfully"
    }