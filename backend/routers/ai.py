from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, UploadFile, status
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import get_db
from models.complaint import Complaint
from models.user import User
from integrations.ai_api import ai_client
from ai.forecasting import evaluate_crop_risk
from utils.dependencies import get_current_user

router = APIRouter(
    prefix="/ai",
    tags=["AI Services & Diagnostics"],
)


class ChatRequest(BaseModel):
    message: str


class ProblemReport(BaseModel):
    category: str  # crop disease, pest, soil, irrigation, market, storage, livestock, finance, government scheme, technology
    subject: str
    description: str


@router.post("/crop-disease")
async def detect_crop_disease(
    file: UploadFile = File(...),
):
    """
    Accepts plant leaf/crop image and returns disease diagnosis, symptoms, and cure.
    Supports real-time image inspection with graceful AI pathology fallback.
    """
    if not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file must be a valid image (JPEG, PNG, WebP).",
        )

    file_bytes = await file.read()
    diagnosis = ai_client.diagnose_crop_disease(
        filename=file.filename or "crop.jpg",
        file_bytes=file_bytes,
    )
    return diagnosis


@router.post("/assistant")
@router.post("/chat")
def chat_with_assistant(
    data: ChatRequest,
):
    """Conversational AI Agricultural Agronomist."""
    response_text = ai_client.ask_assistant(user_message=data.message)
    return {
        "reply": response_text,
        "provider": "AgriNexa Agricultural Intelligence Core",
    }


@router.get("/crop-risk")
def get_crop_risk_forecast(
    crop: str = Query(default="Wheat"),
    season: str = Query(default="Rabi"),
    temperature: float = Query(default=26.0),
    humidity: float = Query(default=68.0),
    rainfall_mm: float = Query(default=0.0),
    disease_history: bool = Query(default=False),
):
    """Early warning crop risk score and preventative advisory."""
    return evaluate_crop_risk(
        crop=crop,
        season=season,
        temperature=temperature,
        humidity=humidity,
        rainfall_mm=rainfall_mm,
        disease_history=disease_history,
    )


@router.post("/farmer-problem")
def report_problem_to_expert(
    data: ProblemReport,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Route farmer problem to university scientists, KVK experts, or department extension officers."""
    complaint = Complaint(
        user_id=current_user.id,
        category=data.category,
        subject=data.subject,
        description=data.description,
        status="open",
        resolution_notes="Dispatched to AgriNexa Agricultural Expert & Scientist Network for review.",
    )
    db.add(complaint)
    db.commit()
    db.refresh(complaint)

    return {
        "ticket_id": complaint.id,
        "category": complaint.category,
        "status": complaint.status,
        "message": f"Problem logged under category '{complaint.category}'. An agriculture expert has been notified.",
    }
