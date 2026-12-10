def evaluate_spoilage_factors(
    crop_name: str,
    temperature_c: float,
    relative_humidity_pct: float,
    ventilation: bool = True,
) -> dict:
    """Evaluate environmental vulnerability to spoilage pathogens & moisture rot."""
    crop = crop_name.lower()
    risks = []
    severity = "LOW"

    # High humidity + moderate heat = fungal/bacterial rot risk
    if relative_humidity_pct > 85 and temperature_c > 22.0:
        risks.append("High risk of fungal rot and bacterial soft rot due to humid stagnant air.")
        severity = "HIGH"
    elif relative_humidity_pct > 75:
        risks.append("Moderate condensation risk; dampness may trigger surface mould.")
        severity = "MEDIUM"

    if temperature_c > 35.0:
        risks.append("Thermal breakdown and rapid moisture loss accelerating dehydration.")
        severity = "HIGH"

    if not ventilation and "onion" in crop or "potato" in crop:
        risks.append("Lack of air circulation will trigger premature sprouting and black heart disease.")
        severity = "HIGH"

    remedies = [
        "Maintain forced ventilation to remove metabolic heat and ethylene buildup.",
        "Store off the ground on slatted wooden crates or food-grade pallets.",
        "Inspect stock every 48 hours for soft spots or discolored skins.",
    ]

    return {
        "crop_name": crop_name,
        "temperature": temperature_c,
        "relative_humidity": relative_humidity_pct,
        "severity": severity,
        "identified_risks": risks or ["Optimal ambient conditions detected."],
        "recommended_preventatives": remedies,
    }
