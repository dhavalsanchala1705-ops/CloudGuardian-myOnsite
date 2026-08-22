from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.audit import AuditLog
from app.schemas.audit import AuditLogSchema

router = APIRouter()

@router.get("/audit", response_model=list[AuditLogSchema])
def get_audit_logs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(AuditLog).offset(skip).limit(limit).all()