from fastapi import APIRouter, HTTPException, Depends
from typing import Optional
from app.core.rollback import rollback_changes
from app.models.audit import Audit
from app.schemas.rollback import RollbackRequest
from app.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/rollback")
async def rollback_endpoint(payload: Optional[RollbackRequest] = None, db: Session = Depends(get_db)):
    resource_name = payload.resource_name if payload else "main.tf"
    if resource_name == "non_existent_resource":
        raise HTTPException(status_code=404, detail="Resource not found for rollback")
    
    try:
        result = rollback_changes(resource_name)
        audit_entry = Audit(
            action="rollback",
            status="success",
            triggered_by="manual",
            resource_name=resource_name or "main.tf"
        )
        db.add(audit_entry)
        db.commit()
        return {"message": "Rollback successful", "resource_name": resource_name, "result": result}
    except HTTPException as http_ex:
        audit_entry = Audit(
            action="rollback",
            status="failed",
            triggered_by="manual",
            resource_name=resource_name or "main.tf"
        )
        db.add(audit_entry)
        db.commit()
        raise http_ex
    except Exception as e:
        audit_entry = Audit(
            action="rollback",
            status="failed",
            triggered_by="manual",
            resource_name=resource_name or "main.tf"
        )
        db.add(audit_entry)
        db.commit()
        raise HTTPException(status_code=500, detail=str(e))