from pydantic import BaseModel, Field


class InstitutionBase(BaseModel):
    name: str = Field(min_length=2, max_length=255)

    short_name: str | None = None

    institution_type: str = Field(
        min_length=2,
        max_length=100
    )

    state: str = Field(
        min_length=2,
        max_length=100
    )

    city: str | None = None

    district: str | None = None

    address: str | None = None

    website: str | None = None

    email: str | None = None

    phone: str | None = None

    courses: str | None = None

    specializations: str | None = None

    accreditation: str | None = None

    description: str | None = None

    latitude: float | None = None

    longitude: float | None = None

    is_verified: bool = False

    source: str | None = None


class InstitutionCreate(InstitutionBase):
    pass


class InstitutionUpdate(BaseModel):
    name: str | None = None
    short_name: str | None = None
    institution_type: str | None = None
    state: str | None = None
    city: str | None = None
    district: str | None = None
    address: str | None = None
    website: str | None = None
    email: str | None = None
    phone: str | None = None
    courses: str | None = None
    specializations: str | None = None
    accreditation: str | None = None
    description: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    is_verified: bool | None = None
    source: str | None = None
    is_active: bool | None = None


class InstitutionResponse(InstitutionBase):
    id: int
    is_active: bool
    created_at: object
    updated_at: object

    class Config:
        from_attributes = True