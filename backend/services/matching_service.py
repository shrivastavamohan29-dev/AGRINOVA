import json
from datetime import datetime
from sqlalchemy.orm import Session
from models.demand import DemandRequest
from models.product_listing import ProductListing
from models.product import Product
from models.match import Match


def calculate_match_score(
    demand: DemandRequest,
    listing: ProductListing,
    product: Product,
) -> tuple[float, dict]:
    """
    Weighted matching algorithm:
    - Product name compatibility: 30%
    - Quantity compatibility: 20%
    - Price compatibility: 25%
    - Distance/Location similarity: 15%
    - Urgency / Recency: 10%
    Total: 100%
    """
    # 1. Product compatibility (30 pts)
    prod_lower = product.name.lower()
    dem_lower = demand.commodity.lower()
    if prod_lower == dem_lower:
        prod_score = 30.0
    elif prod_lower in dem_lower or dem_lower in prod_lower:
        prod_score = 25.0
    else:
        # Check token overlap
        prod_words = set(prod_lower.split())
        dem_words = set(dem_lower.split())
        overlap = prod_words.intersection(dem_words)
        prod_score = 15.0 if overlap else 5.0

    # 2. Quantity compatibility (20 pts)
    # How close is available quantity to requested quantity
    if listing.quantity >= demand.quantity:
        qty_score = 20.0
    else:
        ratio = listing.quantity / demand.quantity
        qty_score = max(5.0, round(ratio * 20.0, 1))

    # 3. Price compatibility (25 pts)
    # Buyer's budget vs Listing price
    if listing.price <= demand.budget:
        price_score = 25.0
    else:
        diff_pct = (listing.price - demand.budget) / demand.budget
        if diff_pct <= 0.10:
            price_score = 20.0
        elif diff_pct <= 0.20:
            price_score = 15.0
        elif diff_pct <= 0.35:
            price_score = 8.0
        else:
            price_score = 2.0

    # 4. Location/Distance compatibility (15 pts)
    loc_listing = (listing.location or "").lower()
    loc_demand = (demand.location or "").lower()
    if loc_listing and loc_demand and (loc_listing in loc_demand or loc_demand in loc_listing):
        loc_score = 15.0
    elif any(word in loc_demand for word in loc_listing.split() if len(word) > 3):
        loc_score = 10.0
    else:
        loc_score = 6.0  # Regional delivery possible

    # 5. Urgency / Recency (10 pts)
    urgency_score = 8.0  # Default standard urgency

    total_score = round(prod_score + qty_score + price_score + loc_score + urgency_score, 1)

    factors = {
        "product_compatibility": prod_score,
        "quantity_match": qty_score,
        "price_compatibility": price_score,
        "location_score": loc_score,
        "urgency_score": urgency_score,
        "listing_price": listing.price,
        "demand_budget": demand.budget,
        "listing_quantity": listing.quantity,
        "demand_quantity": demand.quantity,
    }

    return min(total_score, 100.0), factors


def find_matches_for_demand(demand_id: int, db: Session) -> list[dict]:
    demand = db.query(DemandRequest).filter(DemandRequest.id == demand_id).first()
    if not demand:
        return []

    # Query active listings
    listings = (
        db.query(ProductListing, Product)
        .join(Product, ProductListing.product_id == Product.id)
        .filter(ProductListing.is_active == True)
        .all()
    )

    results = []
    for listing, product in listings:
        # Don't match buyer with themselves
        if listing.seller_id == demand.buyer_id:
            continue

        score, factors = calculate_match_score(demand, listing, product)
        if score >= 35.0:  # Threshold for valid suggestion
            # Check or create Match record in DB
            existing_match = (
                db.query(Match)
                .filter(Match.demand_id == demand.id, Match.listing_id == listing.id)
                .first()
            )
            if not existing_match:
                new_match = Match(
                    demand_id=demand.id,
                    listing_id=listing.id,
                    seller_id=listing.seller_id,
                    buyer_id=demand.buyer_id,
                    match_score=score,
                    factors=json.dumps(factors),
                    status="suggested",
                )
                db.add(new_match)
                db.commit()
                db.refresh(new_match)
                match_id = new_match.id
            else:
                existing_match.match_score = score
                existing_match.factors = json.dumps(factors)
                db.commit()
                match_id = existing_match.id

            results.append({
                "match_id": match_id,
                "demand_id": demand.id,
                "listing_id": listing.id,
                "seller_id": listing.seller_id,
                "product_name": product.name,
                "price": listing.price,
                "quantity": listing.quantity,
                "location": listing.location,
                "match_score": score,
                "factors": factors,
            })

    results.sort(key=lambda x: x["match_score"], reverse=True)
    return results
