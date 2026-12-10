from datetime import datetime
from pydantic import BaseModel, Field


class SchemeVerifyInput(BaseModel):
    scheme_name: str = Field(min_length=2, max_length=200)
    submitted_text: str | None = None
    submitted_url: str | None = None


class SchemeResponse(BaseModel):
    id: int
    name: str
    code: str | None = None
    ministry_department: str | None = None
    description: str
    official_website: str | None = None
    eligibility_criteria: str | None = None
    benefits: str | None = None
    is_active: bool

    class Config:
        from_attributes = True


class SchemeVerificationResponse(BaseModel):
    id: int | None = None
    scheme_name: str
    status: str  # VERIFIED, NEEDS_VERIFICATION, HIGH_RISK
    trust_score: float
    risk_indicators: list[str] = []
    recommendation: str | None = None
    created_at: datetime | None = None
