from fastapi import APIRouter, HTTPException
from app.core.risk_scoring import calculate_current_risk_score, calculate_previous_risk_score

router = APIRouter()

@router.get("/metrics", response_model=dict)
async def get_metrics():
    try:
        current_risk_score = calculate_current_risk_score()
        previous_risk_score = calculate_previous_risk_score()
        risk_reduction_percentage = (
            ((previous_risk_score - current_risk_score) / previous_risk_score) * 100
            if previous_risk_score > 0 else 0
        )

        return {
            "current_risk_score": current_risk_score,
            "previous_risk_score": previous_risk_score,
            "risk_reduction_percentage": risk_reduction_percentage,
            "total_violations": 2,
            "last_scan_time": "2026-08-22T12:00:00Z"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))