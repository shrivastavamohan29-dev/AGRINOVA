from fastapi import APIRouter, Query
from services.market_service import get_market_prices, get_commodity_price_summary

router = APIRouter(
    prefix="/market",
    tags=["Market & Mandi Prices"],
)


@router.get("/prices")
def list_market_prices(
    commodity: str | None = Query(default=None),
    state: str | None = Query(default=None),
):
    """Fetch Mandi / APMC prices across Indian agricultural markets."""
    return get_market_prices(commodity=commodity, state=state)


@router.get("/commodity/{commodity}")
def get_commodity_summary(commodity: str):
    """Get market summary, price distribution, and trends for a specific commodity."""
    return get_commodity_price_summary(commodity)
