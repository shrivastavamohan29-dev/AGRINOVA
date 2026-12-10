from datetime import datetime
from pydantic import BaseModel, Field


class SeminarCreate(BaseModel):
    institution_id: int
    title: str = Field(min_length=3, max_length=200)
    topic: str = Field(min_length=2, max_length=150)
    description: str | None = None
    speaker_name: str
    date: str
    time: str
    venue: str = "Online / AgriNexa Hall"
    max_participants: int = 100


class SeminarResponse(BaseModel):
    id: int
    institution_id: int
    organizer_id: int
    title: str
    topic: str
    description: str | None = None
    speaker_name: str
    date: str
    time: str
    venue: str
    max_participants: int
    status: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class SeminarRequestCreate(BaseModel):
    institution_id: int | None = None
    topic: str = Field(min_length=3, max_length=200)
    preferred_date: str | None = None
    description: str = Field(min_length=5)
    village_district: str = Field(min_length=2, max_length=150)


class SeminarFeedbackCreate(BaseModel):
    rating: float = Field(ge=1.0, le=5.0)
    comments: str | None = None


class CertificateResponse(BaseModel):
    id: int
    certificate_code: str
    recipient_name: str
    title: str
    issued_date: str
    certificate_url: str | None = None

    class Config:
        from_attributes = True
