from integrations.market_api import fetch_mandi_prices_from_api, get_mock_mandi_prices


def get_market_prices(commodity: str | None = None, state: str | None = None) -> list[dict]:
    real_prices = fetch_mandi_prices_from_api(commodity=commodity, state=state)
    if real_prices:
        return real_prices
    return get_mock_mandi_prices(commodity=commodity, state=state)


def get_commodity_price_summary(commodity: str) -> dict:
    prices = get_market_prices(commodity=commodity)
    if not prices:
        return {
            "commodity": commodity,
            "average_price": 2000.0,
            "min_price": 1800.0,
            "max_price": 2200.0,
            "trend": "stable",
            "count": 0,
        }

    avg_modal = sum(p.get("modal_price", 0) for p in prices) / len(prices)
    min_p = min(p.get("min_price", 0) for p in prices)
    max_p = max(p.get("max_price", 0) for p in prices)

    return {
        "commodity": commodity,
        "average_price": round(avg_modal, 2),
        "min_price": min_p,
        "max_price": max_p,
        "unit": "Quintal",
        "market_count": len(prices),
        "markets": prices,
    }
