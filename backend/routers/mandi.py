from fastapi import APIRouter, HTTPException, Query

from integrations.mandi_api import fetch_mandi_prices

router = APIRouter(
    prefix="/market",
    tags=["Mandi Market"]
)


@router.get("/prices")
async def get_mandi_prices(
    state: str | None = Query(default=None),
    district: str | None = Query(default=None),
    market: str | None = Query(default=None),
    commodity: str | None = Query(default=None),
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
):
    try:
        data = await fetch_mandi_prices(
            state=state,
            district=district,
            market=market,
            commodity=commodity,
            limit=limit,
            offset=offset,
        )

        return {
            "total": data.get("total", 0),
            "count": data.get("count", 0),
            "records": data.get("records", []),
        }

    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"Mandi API error: {str(e)}"
        )