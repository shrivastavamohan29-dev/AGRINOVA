def calculate_sell_vs_store(
    crop: str,
    quantity: float,
    current_price: float,
    expected_future_price: float,
    storage_cost_per_unit_day: float,
    days_to_store: int = 30,
    shelf_life_days: int = 60,
    risk_tolerance: str = "moderate",  # low, moderate, aggressive
) -> dict:
    """
    Economic decision engine evaluating net profitability:
    Net Gain from Storing = (Expected Future Price - Storage Cost) - Current Price
    """
    total_storage_cost = storage_cost_per_unit_day * days_to_store
    net_stored_price = expected_future_price - total_storage_cost
    price_difference = net_stored_price - current_price
    profit_margin_pct = (price_difference / current_price * 100) if current_price > 0 else 0

    # Spoilage constraint
    spoilage_risk_factor = days_to_store / max(shelf_life_days, 1)

    if days_to_store > shelf_life_days:
        recommendation = "SELL NOW"
        explanation = (
            f"Storage duration ({days_to_store} days) exceeds crop shelf-life ({shelf_life_days} days). "
            f"Selling immediately avoids complete post-harvest spoilage loss."
        )
        sell_pct = 100
        store_pct = 0

    elif spoilage_risk_factor > 0.8:
        recommendation = "SELL NOW"
        explanation = (
            f"Storage duration ({days_to_store} days) is very close to shelf life limit. "
            f"High spoilage risk outweighs modest expected price premium of ₹{price_difference:.2f}."
        )
        sell_pct = 100
        store_pct = 0

    elif profit_margin_pct > 18.0 and spoilage_risk_factor < 0.5:
        recommendation = "STORE"
        explanation = (
            f"Strong projected price surge of ₹{price_difference:.2f}/unit ({profit_margin_pct:.1f}% net gain after ₹{total_storage_cost:.2f} storage cost). "
            f"Crop shelf-life is safe. Recommended to store for {days_to_store} days."
        )
        sell_pct = 0
        store_pct = 100

    elif profit_margin_pct > 8.0:
        recommendation = "PARTIAL SELL + PARTIAL STORE"
        explanation = (
            f"Moderate net gain of {profit_margin_pct:.1f}% projected. To balance cash flow and capture upside upside while mitigating market risk, "
            f"sell 40% immediately and store 60% in warehouse/cold storage."
        )
        sell_pct = 40
        store_pct = 60

    else:
        recommendation = "SELL NOW"
        explanation = (
            f"Expected future price gain does not justify storage cost of ₹{total_storage_cost:.2f} and risk. "
            f"Selling now provides instant liquidity without storage overhead."
        )
        sell_pct = 100
        store_pct = 0

    sell_qty = round((sell_pct / 100.0) * quantity, 2)
    store_qty = round((store_pct / 100.0) * quantity, 2)

    return {
        "crop": crop,
        "quantity": quantity,
        "recommendation": recommendation,
        "sell_percentage": sell_pct,
        "store_percentage": store_pct,
        "recommended_sell_quantity": sell_qty,
        "recommended_store_quantity": store_qty,
        "current_revenue_estimate": round(quantity * current_price, 2),
        "projected_net_storage_revenue": round(quantity * net_stored_price, 2),
        "net_gain_estimate": round(quantity * price_difference, 2),
        "profit_margin_pct": round(profit_margin_pct, 2),
        "total_storage_cost_per_unit": round(total_storage_cost, 2),
        "explanation": explanation,
    }
