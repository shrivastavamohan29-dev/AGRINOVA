from pydantic import BaseModel


class MandiPrice(BaseModel):
    state: str | None = None
    district: str | None = None
    market: str | None = None
    commodity: str | None = None
    variety: str | None = None
    grade: str | None = None
    arrival_date: str | None = None
    min_price: float | None = None
    max_price: float | None = None
    modal_price: float | None = None


class MandiPriceResponse(BaseModel):
    total: int
    count: int
    records: list[MandiPrice]