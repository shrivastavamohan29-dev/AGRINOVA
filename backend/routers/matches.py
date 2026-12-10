from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models.match import Match
from models.product_listing import ProductListing
from models.demand import DemandRequest
from models.product import Product
from models.user import User
from services.matching_service import calculate_match_score
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/matches",
    tags=["AI Matching"],
)


@router.get("/seller/my")
def get_seller_matching_demands(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Find all open buyer demands that match current farmer's active listings."""
    seller_listings = (
        db.query(ProductListing, Product)
        .join(Product, ProductListing.product_id == Product.id)
        .filter(ProductListing.seller_id == current_user.id, ProductListing.is_active == True)
        .all()
    )

    open_demands = db.query(DemandRequest).filter(DemandRequest.status == "open").all()

    matches = []
    for demand in open_demands:
        for listing, product in seller_listings:
            score, factors = calculate_match_score(demand, listing, product)
            if score >= 35.0:
                matches.append({
                    "demand_id": demand.id,
                    "commodity": demand.commodity,
                    "demand_quantity": demand.quantity,
                    "budget": demand.budget,
                    "demand_location": demand.location,
                    "listing_id": listing.id,
                    "product_name": product.name,
                    "listing_price": listing.price,
                    "listing_quantity": listing.quantity,
                    "match_score": score,
                    "factors": factors,
                })

    matches.sort(key=lambda x: x["match_score"], reverse=True)
    return {"count": len(matches), "matches": matches}


@router.put("/{match_id}/status")
def update_match_status(
    match_id: int,
    status_update: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match not found",
        )
    if match.seller_id != current_user.id and match.buyer_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this match",
        )

    match.status = status_update
    db.commit()
    return {"message": f"Match status updated to {status_update}"}
