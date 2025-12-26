from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.db.models import AIResponse
from app.auth.dependencies import get_current_user

router = APIRouter(
    prefix="/history",
    tags=["User History"]
)


@router.get("/")
def get_user_history(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """
    Get all past AI analysis results for the logged-in user
    """

    records = (
        db.query(AIResponse)
        .filter(AIResponse.user_id == current_user.id)
        .order_by(AIResponse.created_at.desc())
        .all()
    )

    return {
        "user_id": current_user.id,
        "total_records": len(records),
        "history": [
            {
                "analysis_id": r.id,
                "comparison_type": r.comparison_type,
                "ai_response": r.response_json,
                "created_at": r.created_at
            }
            for r in records
        ]
    }
