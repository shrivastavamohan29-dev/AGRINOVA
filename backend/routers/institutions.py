from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from database import get_db
from models.institution import Institution
from schemas.institution import (
    InstitutionCreate,
    InstitutionResponse,
    InstitutionUpdate,
)
from services.institution_service import (
    create_institution,
    delete_institution,
    get_institution,
    get_institution_types,
    get_institutions,
    get_states,
    update_institution,
)


router = APIRouter(
    prefix="/institutions",
    tags=["Institutions Network"],
)


@router.get(
    "/",
    response_model=list[InstitutionResponse]
)
def list_institutions(
    search: str | None = Query(
        default=None
    ),
    state: str | None = Query(
        default=None
    ),
    city: str | None = Query(
        default=None
    ),
    institution_type: str | None = Query(
        default=None
    ),
    course: str | None = Query(
        default=None
    ),
    verified_only: bool = Query(
        default=False
    ),
    skip: int = Query(
        default=0,
        ge=0
    ),
    limit: int = Query(
        default=50,
        ge=1,
        le=200
    ),
    db: Session = Depends(get_db),
):
    return get_institutions(
        db=db,
        search=search,
        state=state,
        city=city,
        institution_type=institution_type,
        course=course,
        verified_only=verified_only,
        skip=skip,
        limit=limit,
    )


@router.get(
    "/states",
    response_model=list[str]
)
def list_states(
    db: Session = Depends(get_db),
):
    return get_states(db)


@router.get(
    "/types",
    response_model=list[str]
)
def list_institution_types(
    db: Session = Depends(get_db),
):
    return get_institution_types(db)


@router.get(
    "/{institution_id}",
    response_model=InstitutionResponse
)
def get_single_institution(
    institution_id: int,
    db: Session = Depends(get_db),
):
    institution = get_institution(
        db,
        institution_id
    )

    if not institution:
        raise HTTPException(
            status_code=404,
            detail="Institution not found"
        )

    return institution


@router.post(
    "/",
    response_model=InstitutionResponse,
    status_code=201
)
def add_institution(
    data: InstitutionCreate,
    db: Session = Depends(get_db),
):
    return create_institution(
        db,
        data
    )


@router.put(
    "/{institution_id}",
    response_model=InstitutionResponse
)
def edit_institution(
    institution_id: int,
    data: InstitutionUpdate,
    db: Session = Depends(get_db),
):
    institution = update_institution(
        db,
        institution_id,
        data
    )

    if not institution:
        raise HTTPException(
            status_code=404,
            detail="Institution not found"
        )

    return institution


@router.delete(
    "/{institution_id}"
)
def remove_institution(
    institution_id: int,
    db: Session = Depends(get_db),
):
    institution = delete_institution(
        db,
        institution_id
    )

    if not institution:
        raise HTTPException(
            status_code=404,
            detail="Institution not found"
        )

    return {
        "message": "Institution deactivated successfully",
        "institution_id": institution_id,
    }