from datetime import datetime, date

# Standard baseline shelf life days at ambient vs controlled/cold storage
SHELF_LIFE_DATABASE = {
    "tomato": {"ambient": 7, "cold_storage": 25, "ventilated": 12},
    "potato": {"ambient": 30, "cold_storage": 180, "ventilated": 60},
    "onion": {"ambient": 45, "cold_storage": 210, "ventilated": 90},
    "wheat": {"ambient": 365, "cold_storage": 730, "ventilated": 365},
    "rice": {"ambient": 365, "cold_storage": 730, "ventilated": 365},
    "soybean": {"ambient": 240, "cold_storage": 500, "ventilated": 300},
    "mustard": {"ambient": 300, "cold_storage": 600, "ventilated": 365},
    "banana": {"ambient": 5, "cold_storage": 18, "ventilated": 8},
    "mango": {"ambient": 6, "cold_storage": 21, "ventilated": 10},
    "cauliflower": {"ambient": 4, "cold_storage": 20, "ventilated": 7},
    "cabbage": {"ambient": 8, "cold_storage": 35, "ventilated": 14},
    "carrot": {"ambient": 7, "cold_storage": 40, "ventilated": 15},
    "green peas": {"ambient": 3, "cold_storage": 14, "ventilated": 5},
}


def calculate_shelf_life(
    crop_name: str,
    harvest_date_str: str,
    storage_condition: str = "ambient",
) -> dict:
    """
    Calculate estimated shelf life, days elapsed, days remaining, and spoilage risk.
    """
    crop_key = crop_name.strip().lower()
    crop_info = SHELF_LIFE_DATABASE.get(crop_key, {"ambient": 14, "cold_storage": 45, "ventilated": 20})
    condition_key = storage_condition.strip().lower()
    if condition_key not in crop_info:
        condition_key = "ambient"

    total_shelf_life = crop_info[condition_key]

    try:
        harvest_dt = datetime.strptime(harvest_date_str, "%Y-%m-%d").date()
    except Exception:
        harvest_dt = date.today()

    today = date.today()
    days_elapsed = max(0, (today - harvest_dt).days)
    remaining_days = max(0, total_shelf_life - days_elapsed)

    pct_remaining = (remaining_days / total_shelf_life) if total_shelf_life > 0 else 0

    if pct_remaining > 0.45:
        spoilage_risk = "SAFE"
        guidance = "Produce is fresh with prime market viability."
    elif pct_remaining > 0.15:
        spoilage_risk = "WARNING"
        guidance = "Produce is maturing. Consider selling within this week or shifting to cold storage."
    else:
        spoilage_risk = "HIGH RISK"
        guidance = "Immediate action required! Trigger Stock Rescue or process into secondary products."

    return {
        "crop_name": crop_name,
        "harvest_date": str(harvest_dt),
        "storage_condition": condition_key,
        "estimated_shelf_life_days": total_shelf_life,
        "days_elapsed": days_elapsed,
        "remaining_days": remaining_days,
        "spoilage_risk": spoilage_risk,
        "guidance": guidance,
    }
