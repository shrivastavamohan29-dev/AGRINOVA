import os
import httpx
from dotenv import load_dotenv

load_dotenv()

MANDI_API_URL = os.getenv(
    "MANDI_API_URL",
    "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"
)

MANDI_API_KEY = os.getenv("579b464db66ec23bdd000001cdd3946e44ce4aad7209ff7b23ac571b&format=json&limit=10")


async def fetch_mandi_prices(
    state: str | None = None,
    district: str | None = None,
    market: str | None = None,
    commodity: str | None = None,
    limit: int = 50,
    offset: int = 0,
):
    params = {
        "api-key": MANDI_API_KEY,
        "format": "json",
        "limit": limit,
        "offset": offset,
    }

    if state:
        params["filters[state]"] = state

    if district:
        params["filters[district]"] = district

    if market:
        params["filters[market]"] = market

    if commodity:
        params["filters[commodity]"] = commodity

    async with httpx.AsyncClient(timeout=60.0) as client:
        try:
            response = await client.get(
                MANDI_API_URL,
                params=params,
            )

            print("MANDI STATUS:", response.status_code)
            print("MANDI URL:", response.url)
            print("MANDI RESPONSE:", response.text[:1000])

            response.raise_for_status()

            return response.json()

        except Exception as e:
            print("MANDI ERROR TYPE:", type(e).__name__)
            print("MANDI ERROR:", repr(e))
            raise