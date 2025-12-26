from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from app.services.xml_service import process_xml_file
from app.services.baseline_service import get_last_7_days_data
from app.services.gemini_service import analyze_health_with_gemini

from app.auth.dependencies import get_current_user
from app.db import get_db
from app.db.models import AIResponse

router = APIRouter(tags=["Normal Human Comparison"])


@router.post("/compare-normal")
async def compare_with_normal_person(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """
    Compare user's last 7 days with a normal healthy human reference
    """

    # 1️⃣ Parse XML
    full_data = process_xml_file(file)

    # 2️⃣ Get last 7 days
    last_7_days_data = get_last_7_days_data(full_data)

    if len(last_7_days_data) < 5:
        return {
            "message": "Not enough recent data to compare with normal baseline",
            "days_found": len(last_7_days_data)
        }

    # 3️⃣ AI analysis
    ai_result = analyze_health_with_gemini(
        last_20_days_data=last_7_days_data,
        mode="normal_comparison"
    )

    # 4️⃣ STORE IN SAME TABLE (different type)
    record = AIResponse(
        user_id=current_user.id,
        comparison_type="user_vs_normal",
        response_json=ai_result
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    # 5️⃣ Return response
    return {
        "analysis_id": record.id,
        "comparison_type": "user_vs_normal",
        "days_provided_to_ai": len(last_7_days_data),
        "ai_analysis": ai_result
    }
