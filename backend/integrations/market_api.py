import requests
from config import settings


def fetch_mandi_prices_from_api(commodity: str | None = None, state: str | None = None) -> list[dict] | None:
    """Fetch from government Agmarknet / data.gov.in if key is provided."""
    api_key = settings.AGMARKNET_API_KEY
    if not api_key:
        return None

    try:
        url = f"https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070?api-key={api_key}&format=json&limit=50"
        if state:
            url += f"&filters[state]={state}"
        if commodity:
            url += f"&filters[commodity]={commodity}"
        resp = requests.get(url, timeout=5)
        if resp.status_code == 200:
            records = resp.json().get("records", [])
            results = []
            for r in records:
                results.append({
                    "state": r.get("state"),
                    "district": r.get("district"),
                    "market": r.get("market"),
                    "commodity": r.get("commodity"),
                    "variety": r.get("variety", "Normal"),
                    "min_price": float(r.get("min_price", 0)),
                    "max_price": float(r.get("max_price", 0)),
                    "modal_price": float(r.get("modal_price", 0)),
                    "date": r.get("arrival_date"),
                    "source": "Agmarknet Live API",
                })
            return results
    except Exception:
        pass
    return None


def get_mock_mandi_prices(commodity: str | None = None, state: str | None = None) -> list[dict]:
    """Comprehensive fallback Indian Mandi live data."""
    all_data = [
        {"state": "Uttar Pradesh", "district": "Varanasi", "market": "Varanasi Mandi", "commodity": "Wheat", "variety": "Sharbati", "min_price": 2250.0, "max_price": 2450.0, "modal_price": 2380.0, "unit": "Quintal", "trend": "up", "change_pct": 2.4, "date": "Today"},
        {"state": "Uttar Pradesh", "district": "Lucknow", "market": "Lucknow Grain Market", "commodity": "Basmati Rice", "variety": "1121 Pusa", "min_price": 3800.0, "max_price": 4250.0, "modal_price": 4100.0, "unit": "Quintal", "trend": "up", "change_pct": 1.8, "date": "Today"},
        {"state": "Punjab", "district": "Ludhiana", "market": "Ludhiana Mandi", "commodity": "Wheat", "variety": "Kalyan Sona", "min_price": 2300.0, "max_price": 2480.0, "modal_price": 2420.0, "unit": "Quintal", "trend": "stable", "change_pct": 0.0, "date": "Today"},
        {"state": "Madhya Pradesh", "district": "Indore", "market": "Indore Mandi", "commodity": "Soybean", "variety": "Yellow", "min_price": 4500.0, "max_price": 4850.0, "modal_price": 4720.0, "unit": "Quintal", "trend": "up", "change_pct": 3.1, "date": "Today"},
        {"state": "Maharashtra", "district": "Nashik", "market": "Lasalgaon Mandi", "commodity": "Onion", "variety": "Red Garwa", "min_price": 1400.0, "max_price": 2100.0, "modal_price": 1850.0, "unit": "Quintal", "trend": "down", "change_pct": -4.2, "date": "Today"},
        {"state": "Karnataka", "district": "Kolar", "market": "Kolar APMC", "commodity": "Tomato", "variety": "Hybrid", "min_price": 1200.0, "max_price": 1700.0, "modal_price": 1500.0, "unit": "Quintal", "trend": "up", "change_pct": 5.5, "date": "Today"},
        {"state": "Gujarat", "district": "Rajkot", "market": "Rajkot Mandi", "commodity": "Cotton", "variety": "Shankar-6", "min_price": 7100.0, "max_price": 7650.0, "modal_price": 7400.0, "unit": "Quintal", "trend": "up", "change_pct": 1.2, "date": "Today"},
        {"state": "Rajasthan", "district": "Kota", "market": "Bhamashah Mandi", "commodity": "Mustard", "variety": "Black Bold", "min_price": 5200.0, "max_price": 5600.0, "modal_price": 5450.0, "unit": "Quintal", "trend": "stable", "change_pct": 0.4, "date": "Today"},
        {"state": "Uttar Pradesh", "district": "Agra", "market": "Agra Mandi", "commodity": "Potato", "variety": "Jyoti", "min_price": 950.0, "max_price": 1250.0, "modal_price": 1100.0, "unit": "Quintal", "trend": "down", "change_pct": -2.0, "date": "Today"},
        {"state": "Bihar", "district": "Patna", "market": "Mithapur Mandi", "commodity": "Maize", "variety": "Desi", "min_price": 2000.0, "max_price": 2250.0, "modal_price": 2150.0, "unit": "Quintal", "trend": "up", "change_pct": 1.5, "date": "Today"},
    ]

    filtered = all_data
    if state:
        filtered = [d for d in filtered if state.lower() in d["state"].lower()]
    if commodity:
        filtered = [d for d in filtered if commodity.lower() in d["commodity"].lower()]
    return filtered
