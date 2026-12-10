from sqlalchemy import or_
from sqlalchemy.orm import Session

from models.institution import Institution
from schemas.institution import (
    InstitutionCreate,
    InstitutionUpdate,
)


def create_institution(
    db: Session,
    data: InstitutionCreate
):
    institution = Institution(
        **data.model_dump()
    )

    db.add(institution)
    db.commit()
    db.refresh(institution)

    return institution


def get_institution(
    db: Session,
    institution_id: int
):
    return (
        db.query(Institution)
        .filter(
            Institution.id == institution_id,
            Institution.is_active == True
        )
        .first()
    )


def get_institutions(
    db: Session,
    search: str | None = None,
    state: str | None = None,
    city: str | None = None,
    institution_type: str | None = None,
    course: str | None = None,
    verified_only: bool = False,
    skip: int = 0,
    limit: int = 50,
):
    query = db.query(Institution).filter(
        Institution.is_active == True
    )

    if search:
        search_term = f"%{search}%"

        query = query.filter(
            or_(
                Institution.name.ilike(search_term),
                Institution.short_name.ilike(search_term),
                Institution.description.ilike(search_term),
                Institution.courses.ilike(search_term),
            )
        )

    if state:
        query = query.filter(
            Institution.state.ilike(state)
        )

    if city:
        query = query.filter(
            Institution.city.ilike(city)
        )

    if institution_type:
        query = query.filter(
            Institution.institution_type.ilike(
                institution_type
            )
        )

    if course:
        query = query.filter(
            Institution.courses.ilike(
                f"%{course}%"
            )
        )

    if verified_only:
        query = query.filter(
            Institution.is_verified == True
        )

    return (
        query
        .order_by(Institution.name.asc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def update_institution(
    db: Session,
    institution_id: int,
    data: InstitutionUpdate
):
    institution = (
        db.query(Institution)
        .filter(
            Institution.id == institution_id
        )
        .first()
    )

    if not institution:
        return None

    update_data = data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(institution, key, value)

    db.commit()
    db.refresh(institution)

    return institution


def delete_institution(
    db: Session,
    institution_id: int
):
    institution = (
        db.query(Institution)
        .filter(
            Institution.id == institution_id
        )
        .first()
    )

    if not institution:
        return None

    institution.is_active = False

    db.commit()
    db.refresh(institution)

    return institution


def get_states(db: Session):
    rows = (
        db.query(Institution.state)
        .filter(
            Institution.is_active == True
        )
        .distinct()
        .order_by(Institution.state.asc())
        .all()
    )

    return [row[0] for row in rows]


def get_institution_types(db: Session):
    rows = (
        db.query(Institution.institution_type)
        .filter(
            Institution.is_active == True
        )
        .distinct()
        .order_by(
            Institution.institution_type.asc()
        )
        .all()
    )

    return [row[0] for row in rows]