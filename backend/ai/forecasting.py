def evaluate_crop_risk(
    crop: str,
    season: str = "Rabi",
    temperature: float = 26.0,
    humidity: float = 65.0,
    rainfall_mm: float = 0.0,
    disease_history: bool = False,
) -> dict:
    """
    Early warning risk evaluation engine synthesizing weather, agronomic stages, and microclimate risk factors.
    """
    risk_score = 0
    reasons = []

    # 1. Temperature extremes
    if temperature > 38.0:
        risk_score += 35
        reasons.append(f"Extreme heat ({temperature}°C) causes pollen sterility, flower drop, and accelerated transpiration.")
    elif temperature < 5.0:
        risk_score += 35
        reasons.append(f"Chilling / frost injury threat ({temperature}°C) damaging tender terminal shoots.")
    elif temperature > 32.0:
        risk_score += 15
        reasons.append(f"Elevated temperature ({temperature}°C) causing thermal stress.")

    # 2. Humidity & Fungal Pathogen pressure
    if humidity > 82.0:
        risk_score += 30
        reasons.append(f"High relative humidity ({humidity}%) creates a saturated microclimate conducive to rapid fungal spore germination.")
    elif humidity < 25.0:
        risk_score += 15
        reasons.append(f"Extremely dry air ({humidity}%) accelerates moisture deficit and mite infestation risk.")

    # 3. Rainfall anomalies
    if rainfall_mm > 50.0:
        risk_score += 40
        reasons.append(f"Heavy rainfall ({rainfall_mm} mm) poses waterlogging and root asphyxiation risk.")
    elif rainfall_mm > 15.0 and season.lower() == "rabi":
        risk_score += 20
        reasons.append("Unseasonal precipitation during Rabi maturity stage increases lodging and grain blackening.")

    # 4. Disease history
    if disease_history:
        risk_score += 20
        reasons.append("Historical presence of endemic pathogens increases recurrence probability.")

    # Categorize risk level
    if risk_score >= 50:
        risk_level = "HIGH"
        preventative_action = "Take proactive chemical/biological preventative measures immediately. Inspect fields daily."
    elif risk_score >= 25:
        risk_level = "MEDIUM"
        preventative_action = "Moderate vigilance needed. Optimize irrigation cycles and keep fungicides on standby."
    else:
        risk_level = "LOW"
        preventative_action = "Weather and environmental conditions are stable for current crop growth."

    return {
        "crop": crop,
        "season": season,
        "temperature": temperature,
        "humidity": humidity,
        "rainfall_mm": rainfall_mm,
        "risk_level": risk_level,
        "risk_score": min(risk_score, 100),
        "reasons": reasons or ["Weather parameters within optimum physiological ranges."],
        "recommended_action": preventative_action,
    }
