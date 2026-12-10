from integrations.weather_api import fetch_real_weather, get_mock_weather


def analyze_weather_for_agriculture(city: str) -> dict:
    weather = fetch_real_weather(city)
    if not weather:
        weather = get_mock_weather(city)

    temp = weather["temperature"]
    humidity = weather["humidity"]
    rain = weather.get("rain_1h", 0.0)
    wind = weather.get("wind_speed", 10.0)
    condition = weather.get("condition", "").lower()

    # Rain risk
    if rain > 5.0 or "rain" in condition or "thunderstorm" in condition:
        rain_risk = "HIGH"
    elif rain > 0.0 or humidity > 80:
        rain_risk = "MEDIUM"
    else:
        rain_risk = "LOW"

    # Harvest risk
    if rain_risk == "HIGH" or wind > 25.0:
        harvest_risk = "HIGH"
        harvest_advice = "Delay grain and pulse harvesting to prevent dampness and fungal rot."
    elif rain_risk == "MEDIUM" or humidity > 75:
        harvest_risk = "MEDIUM"
        harvest_advice = "Proceed with caution. Cover harvested heaps with tarpaulins immediately."
    else:
        harvest_risk = "LOW"
        harvest_advice = "Ideal conditions for harvesting, sun-drying crops, and transport."

    # Spray recommendation (Pesticides/Fungicides)
    if rain_risk in ["MEDIUM", "HIGH"] or wind > 18.0:
        spray_rec = "Not Recommended: Spray wash-off or chemical drift likely due to wind/rain."
        spray_status = "AVOID"
    elif humidity > 85:
        spray_rec = "Caution: High relative humidity slows absorption. Prefer systemic sprays."
        spray_status = "CAUTION"
    else:
        spray_rec = "Favorable: Moderate wind and dry canopy ensure optimal chemical adherence."
        spray_status = "FAVORABLE"

    # Irrigation recommendation
    if rain > 2.0 or humidity > 80:
        irrigation_rec = "Postpone Irrigation: Soil profile has sufficient moisture from rain/humidity."
        irrigation_status = "POSTPONE"
    elif temp > 32.0:
        irrigation_rec = "High Evaporative Loss: Schedule drip/light irrigation during early morning or evening."
        irrigation_status = "URGENT_EVENING"
    else:
        irrigation_rec = "Normal Irrigation: Proceed according to regular crop stage schedule."
        irrigation_status = "NORMAL"

    return {
        "raw_weather": weather,
        "agricultural_advisory": {
            "rain_risk": rain_risk,
            "harvest_risk": harvest_risk,
            "harvest_advice": harvest_advice,
            "spray_status": spray_status,
            "spray_recommendation": spray_rec,
            "irrigation_status": irrigation_status,
            "irrigation_recommendation": irrigation_rec,
            "disclaimer": "Advisories are algorithmically generated guidance for farming planning and do not claim scientific/meteorological certainty.",
        }
    }
