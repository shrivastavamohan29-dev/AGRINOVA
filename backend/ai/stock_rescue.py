def evaluate_stock_rescue_options(
    crop_name: str,
    quantity: float,
    unit: str,
    days_remaining: int,
    base_price: float,
    current_market_price: float,
    location: str | None = None,
) -> dict:
    """Detect distress / perishability urgency and formulate proactive liquidation & salvage pathways."""
    distress_level = "LOW"
    discount_recommended = 0.0

    if days_remaining <= 3:
        distress_level = "CRITICAL"
        discount_recommended = 35.0  # 35% discount for immediate flash sale
    elif days_remaining <= 7:
        distress_level = "HIGH"
        discount_recommended = 20.0
    elif days_remaining <= 14:
        distress_level = "MODERATE"
        discount_recommended = 10.0

    suggested_price = round(base_price * (1.0 - (discount_recommended / 100.0)), 2)

    rescue_channels = []

    # 1. Flash Sale / Discount to local retail buyers
    rescue_channels.append({
        "channel": "Flash Marketplace Discount",
        "action": f"List with a {discount_recommended:.0f}% discount at ₹{suggested_price}/{unit} to clear within 48 hours.",
        "expected_recovery_pct": 100 - discount_recommended,
    })

    # 2. Food Processing / Pulp / Drying
    crop_lower = crop_name.lower()
    if any(k in crop_lower for k in ["tomato", "mango", "chilli", "onion", "ginger", "garlic", "apple"]):
        rescue_channels.append({
            "channel": "Agro-Processing & Value Addition",
            "action": f"Connect with local fruit/vegetable processing units for puree, sun-drying, ketchup, or paste conversion.",
            "expected_recovery_pct": 70.0,
        })

    # 3. Animal Feed / Fodder
    rescue_channels.append({
        "channel": "Animal Feed & Dairy Farms",
        "action": f"Offer surplus {crop_name} to local cattle and poultry farmers as high-energy feed supplement.",
        "expected_recovery_pct": 45.0,
    })

    # 4. Organic Compost / Bio-gas
    rescue_channels.append({
        "channel": "Bio-Methanation & Organic Compost",
        "action": "Redirect non-consumable residue to organic vermicompost units or community biogas digesters.",
        "expected_recovery_pct": 25.0,
    })

    return {
        "crop_name": crop_name,
        "quantity": quantity,
        "unit": unit,
        "days_remaining": days_remaining,
        "distress_level": distress_level,
        "original_price": base_price,
        "recommended_discount_pct": discount_recommended,
        "discounted_rescue_price": suggested_price,
        "rescue_channels": rescue_channels,
        "urgency_note": (
            "Immediate listing discount recommended to prevent total loss."
            if distress_level in ["CRITICAL", "HIGH"]
            else "Stock health acceptable; monitor demand velocity."
        ),
    }
