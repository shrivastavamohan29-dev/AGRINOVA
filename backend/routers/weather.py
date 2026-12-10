from fastapi import APIRouter, Query
from services.weather_service import analyze_weather_for_agriculture

router = APIRouter(
    prefix="/weather",
    tags=["Weather & Agro-Advisories"],
)


@router.get("/{city}")
def get_weather_advisory(city: str):
    """
    Get weather data along with specialized agriculture risk advisories:
    - Rain risk
    - Harvest safety
    - Spray window status
    - Irrigation recommendation
    """
    return analyze_weather_for_agriculture(city)
