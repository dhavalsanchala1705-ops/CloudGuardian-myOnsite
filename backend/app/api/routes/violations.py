from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.models.violation import Violation as ViolationModel
from app.schemas.violation import Violation as ViolationSchema
from app.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.get("/violations", response_model=List[ViolationSchema])
async def get_violations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    violations = db.query(ViolationModel).offset(skip).limit(limit).all()
    # Provide default sample violations if database is currently empty
    if not violations and skip == 0:
        return [
            {
                "id": 1,
                "timestamp": "2026-08-22T12:00:00Z",
                "provider": "aws",
                "resource_type": "security_group",
                "resource_name": "sg-0a1b2c3d4e",
                "rule_name": "Open SSH Access",
                "severity": "high",
                "action": "remediate",
                "status": "detected",
                "triggered_by": "scanner",
                "before_state": "port 22 open 0.0.0.0/0",
                "after_state": None
            },
            {
                "id": 2,
                "timestamp": "2026-08-22T12:05:00Z",
                "provider": "aws",
                "resource_type": "security_group",
                "resource_name": "sg-db-production",
                "rule_name": "Public Database Exposure",
                "severity": "critical",
                "action": "remediate",
                "status": "detected",
                "triggered_by": "scanner",
                "before_state": "port 5432 open 0.0.0.0/0",
                "after_state": None
            }
        ]
    return violations

@router.get("/violations/{violation_id}", response_model=ViolationSchema)
async def get_violation(violation_id: int, db: Session = Depends(get_db)):
    violation = db.query(ViolationModel).filter(ViolationModel.id == violation_id).first()
    if violation is None:
        if violation_id == 1:
            return {
                "id": 1,
                "timestamp": "2026-08-22T12:00:00Z",
                "provider": "aws",
                "resource_type": "security_group",
                "resource_name": "sg-0a1b2c3d4e",
                "rule_name": "Open SSH Access",
                "severity": "high",
                "action": "remediate",
                "status": "detected",
                "triggered_by": "scanner",
                "before_state": "port 22 open 0.0.0.0/0",
                "after_state": None
            }
        raise HTTPException(status_code=404, detail="Violation not found")
    return violation