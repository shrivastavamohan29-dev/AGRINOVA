from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parents[1]

sys.path.append(str(BASE_DIR))

from database import SessionLocal
from services.institution_import_service import (
    import_institutions_from_json,
)


def main():

    db = SessionLocal()

    try:

        data_file = (
            BASE_DIR
            / "data"
            / "institutions.json"
        )

        result = import_institutions_from_json(
            db=db,
            file_path=str(data_file),
        )

        print()
        print("===================================")
        print(" AgriNexa Institution Import")
        print("===================================")
        print(
            f"Total   : {result['total']}"
        )
        print(
            f"Created : {result['created']}"
        )
        print(
            f"Updated : {result['updated']}"
        )
        print(
            f"Skipped : {result['skipped']}"
        )
        print("===================================")

    finally:
        db.close()


if __name__ == "__main__":
    main()