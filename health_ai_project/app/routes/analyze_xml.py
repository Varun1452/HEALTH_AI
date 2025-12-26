from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session

from app.services.xml_service import process_xml_file
from app.services.baseline_service import get_last_20_days_data
from app.services.gemini_service import analyze_health_with_gemini

from app.auth.dependencies import get_current_user
from app.db import get_db
from app.db.models import AIResponse

router = APIRouter(
    tags=["User Baseline Comparison"]
)


@router.post("/analyze-xml")
async def analyze_xml(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Compare user's last 7 days with user's own short-term baseline (previous 13 days)
    """

    # 1️⃣ Parse XML
    try:
        full_data = process_xml_file(file)
    except Exception as e:
        raise HTTPException(status_code=400, detail="Invalid XML file")

    # 2️⃣ Extract last 20 days
    last_20_days_data = get_last_20_days_data(full_data)

    if len(last_20_days_data) < 10:
        return {
            "message": "Not enough recent data for meaningful analysis",
            "days_found": len(last_20_days_data),
        }

    # 3️⃣ AI analysis
    ai_result = analyze_health_with_gemini(
        last_20_days_data=last_20_days_data,
        mode="user_baseline",
    )

    # 4️⃣ Save AI response in DB
    record = AIResponse(
        user_id=current_user.id,
        comparison_type="user_vs_self",
        response_json=ai_result,   # JSON column → dict is OK
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    # 5️⃣ Return response
    return {
        "analysis_id": record.id,
        "user_id": current_user.id,
        "comparison_type": "user_vs_self",
        "days_provided_to_ai": len(last_20_days_data),
        "ai_analysis": ai_result,
        "created_at": record.created_at,
    }
