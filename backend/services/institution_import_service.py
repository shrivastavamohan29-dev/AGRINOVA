import json
from pathlib import Path

from sqlalchemy.orm import Session

from models.institution import Institution


def import_institutions_from_json(
    db: Session,
    file_path: str,
):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    with path.open("r", encoding="utf-8") as file:
        institutions = json.load(file)

    created = 0
    updated = 0
    skipped = 0

    for data in institutions:

        name = data.get("name")

        if not name:
            skipped += 1
            continue

        existing = (
            db.query(Institution)
            .filter(Institution.name == name)
            .first()
        )

        if existing:
            for key, value in data.items():
                if hasattr(existing, key):
                    setattr(existing, key, value)

            updated += 1

        else:
            institution = Institution(**data)
            db.add(institution)
            created += 1

    db.commit()

    return {
        "total": len(institutions),
        "created": created,
        "updated": updated,
        "skipped": skipped,
    }