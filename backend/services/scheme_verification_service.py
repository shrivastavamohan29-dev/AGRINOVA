import json
from sqlalchemy.orm import Session

from models.scheme import GovernmentScheme, SchemeVerificationLog
from integrations.government_api import OFFICIAL_GOVERNMENT_SCHEMES
from ai.scheme_guard import analyze_scheme_authenticity


def seed_government_schemes_if_needed(db: Session):
    count = db.query(GovernmentScheme).count()
    if count == 0:
        for s in OFFICIAL_GOVERNMENT_SCHEMES:
            scheme = GovernmentScheme(
                name=s["name"],
                code=s.get("code"),
                ministry_department=s.get("ministry_department"),
                description=s["description"],
                official_website=s.get("official_website"),
                eligibility_criteria=s.get("eligibility_criteria"),
                benefits=s.get("benefits"),
                is_active=True,
            )
            db.add(scheme)
        db.commit()


def verify_scheme(
    db: Session,
    user_id: int,
    scheme_name: str,
    submitted_text: str | None = None,
    submitted_url: str | None = None,
) -> dict:
    analysis = analyze_scheme_authenticity(
        scheme_name=scheme_name,
        submitted_text=submitted_text,
        submitted_url=submitted_url,
    )

    log = SchemeVerificationLog(
        user_id=user_id,
        scheme_name=scheme_name,
        submitted_text=submitted_text,
        submitted_url=submitted_url,
        status=analysis["status"],
        trust_score=analysis["trust_score"],
        risk_indicators=json.dumps(analysis["risk_indicators"]),
        recommendation=analysis["recommendation"],
    )
    db.add(log)
    db.commit()
    db.refresh(log)

    return {
        "id": log.id,
        "scheme_name": log.scheme_name,
        "status": log.status,
        "trust_score": log.trust_score,
        "risk_indicators": analysis["risk_indicators"],
        "recommendation": log.recommendation,
        "matched_official_scheme": analysis.get("matched_official_scheme"),
        "disclaimer": analysis["disclaimer"],
        "created_at": log.created_at,
    }
