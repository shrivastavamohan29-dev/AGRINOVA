from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from database import get_db
from models.product import Product
from models.product_listing import ProductListing
from models.category import Category
from models.user import User

from schemas.product_listing import (
    ProductListingCreate,
    ProductListingUpdate,
    ProductListingResponse,
)

from utils.dependencies import get_current_user


router = APIRouter(
    prefix="/marketplace",
    tags=["Marketplace"],
)


def build_listing_response(db: Session, listing: ProductListing):
    product = (
        db.query(Product)
        .filter(Product.id == listing.product_id)
        .first()
    )

    category = None
    seller_name = None

    if product:
        category = (
            db.query(Category)
            .filter(Category.id == product.category_id)
            .first()
        )

    seller = (
        db.query(User)
        .filter(User.id == listing.seller_id)
        .first()
    )

    return {
        "id": listing.id,
        "product_id": listing.product_id,
        "seller_id": listing.seller_id,
        "price": listing.price,
        "quantity": listing.quantity,
        "location": listing.location,
        "listing_type": listing.listing_type,
        "is_active": listing.is_active,
        "product_name": product.name if product else None,
        "category": category.name if category else None,
        "seller_name": seller.name if seller else None,
    }


# ============================================================
# CREATE LISTING
# ============================================================

@router.post(
    "/listings",
    response_model=ProductListingResponse,
)
def create_listing(
    data: ProductListingCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    product = (
        db.query(Product)
        .filter(Product.id == data.product_id)
        .first()
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    if product.seller_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You do not own this product",
        )

    listing = ProductListing(
        product_id=data.product_id,
        seller_id=current_user.id,
        price=data.price,
        quantity=data.quantity,
        location=data.location,
        listing_type=data.listing_type,
    )

    db.add(listing)
    db.commit()
    db.refresh(listing)

    return build_listing_response(db, listing)


# ============================================================
# GET ALL LISTINGS
# ============================================================

@router.get(
    "/listings",
    response_model=list[ProductListingResponse],
)
def get_listings(
    listing_type: str | None = None,
    location: str | None = None,
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    db: Session = Depends(get_db),
):
    query = db.query(ProductListing).filter(
        ProductListing.is_active == True
    )

    if listing_type:
        query = query.filter(
            ProductListing.listing_type == listing_type
        )

    if location:
        query = query.filter(
            ProductListing.location.ilike(f"%{location}%")
        )

    if min_price is not None:
        query = query.filter(
            ProductListing.price >= min_price
        )

    if max_price is not None:
        query = query.filter(
            ProductListing.price <= max_price
        )

    listings = query.order_by(
        ProductListing.id.desc()
    ).all()

    return [
        build_listing_response(db, listing)
        for listing in listings
    ]


# ============================================================
# GET SINGLE LISTING
# ============================================================

@router.get(
    "/listings/{listing_id}",
    response_model=ProductListingResponse,
)
def get_listing(
    listing_id: int,
    db: Session = Depends(get_db),
):
    listing = (
        db.query(ProductListing)
        .filter(
            ProductListing.id == listing_id,
            ProductListing.is_active == True,
        )
        .first()
    )

    if not listing:
        raise HTTPException(
            status_code=404,
            detail="Listing not found",
        )

    return build_listing_response(db, listing)


# ============================================================
# UPDATE LISTING
# ============================================================

@router.put(
    "/listings/{listing_id}",
    response_model=ProductListingResponse,
)
def update_listing(
    listing_id: int,
    data: ProductListingUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    listing = (
        db.query(ProductListing)
        .filter(ProductListing.id == listing_id)
        .first()
    )

    if not listing:
        raise HTTPException(
            status_code=404,
            detail="Listing not found",
        )

    if listing.seller_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You do not own this listing",
        )

    if data.price is not None:
        listing.price = data.price

    if data.quantity is not None:
        listing.quantity = data.quantity

    if data.location is not None:
        listing.location = data.location

    if data.listing_type is not None:
        listing.listing_type = data.listing_type

    if data.is_active is not None:
        listing.is_active = data.is_active

    db.commit()
    db.refresh(listing)

    return build_listing_response(db, listing)


# ============================================================
# MY LISTINGS
# ============================================================

@router.get(
    "/listings/seller/my",
    response_model=list[ProductListingResponse],
)
def get_my_listings(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    listings = (
        db.query(ProductListing)
        .filter(
            ProductListing.seller_id == current_user.id
        )
        .order_by(ProductListing.id.desc())
        .all()
    )

    return [
        build_listing_response(db, listing)
        for listing in listings
    ]