import requests
from config import settings


def fetch_real_weather(city: str) -> dict | None:
    """Fetch weather data from OpenWeatherMap if key is provided."""
    api_key = settings.OPENWEATHER_API_KEY
    if not api_key:
        return None

    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        resp = requests.get(url, timeout=4)
        if resp.status_code == 200:
            data = resp.json()
            return {
                "city": data.get("name", city),
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "wind_speed": data["wind"]["speed"],
                "rain_1h": data.get("rain", {}).get("1h", 0.0),
                "description": data["weather"][0]["description"].capitalize() if data.get("weather") else "Clear Sky",
                "condition": data["weather"][0]["main"] if data.get("weather") else "Clear",
                "source": "OpenWeatherMap Live",
            }
    except Exception:
        pass
    return None


def get_mock_weather(city: str) -> dict:
    """Realistic agriculture-oriented mock weather fallback."""
    # Deterministic values based on city name characters
    seed = sum(ord(c) for c in city) % 10
    temps = [24.5, 28.0, 31.2, 19.5, 27.3, 33.0, 22.8, 26.4, 29.8, 25.0]
    humidities = [65, 78, 52, 85, 60, 45, 82, 70, 58, 62]
    conditions = ["Clear Sky", "Scattered Clouds", "Moderate Rain", "Sunny", "Overcast", "Partly Cloudy", "Light Drizzle", "Breezy", "Sunny", "Mild Mist"]

    temp = temps[seed]
    humidity = humidities[seed]
    condition = conditions[seed]
    rain = 4.2 if "Rain" in condition else (1.0 if "Drizzle" in condition else 0.0)

    return {
        "city": city.title(),
        "temperature": temp,
        "feels_like": temp + 1.5,
        "humidity": humidity,
        "wind_speed": 12.5,
        "rain_1h": rain,
        "description": condition,
        "condition": "Rain" if rain > 0 else "Clear",
        "source": "AgriNexa Agricultural Meteorological Service (Fallback Demo)",
    }