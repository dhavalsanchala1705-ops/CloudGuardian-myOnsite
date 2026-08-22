from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.violation import Violation
from ..models.audit import Audit
from ..models.resource import Resource

def get_violation(db: Session = Depends(get_db), violation_id: int):
    violation = db.query(Violation).filter(Violation.id == violation_id).first()
    if violation is None:
        raise HTTPException(status_code=404, detail="Violation not found")
    return violation

def get_audit(db: Session = Depends(get_db), audit_id: int):
    audit = db.query(Audit).filter(Audit.id == audit_id).first()
    if audit is None:
        raise HTTPException(status_code=404, detail="Audit log not found")
    return audit

def get_resource(db: Session = Depends(get_db), resource_id: int):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if resource is None:
        raise HTTPException(status_code=404, detail="Resource not found")
    return resource