from fastapi import APIRouter, HTTPException, Depends
import os
from typing import Optional, Dict, Any
from app.core.remediation.simulation import simulate_remediation
from app.core.remediation.production import apply_remediation
from app.schemas.violation import Violation as ViolationSchema
from app.schemas.remediation import RemediationRequest, RemediationResponse
from app.utils.file_ops import backup_terraform_file
from app.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/remediate")
async def remediate_violation(
    request: Optional[RemediationRequest] = None,
    db: Session = Depends(get_db)
):
    try:
        resource_name = request.resource_name if request else "main.tf"
        mode = request.mode if request else os.getenv("MODE", "simulation")

        # Backup current Terraform config
        backup_terraform_file(resource_name)

        if mode == "simulation":
            result = simulate_remediation(request or resource_name)
        else:
            result = await apply_remediation(request or resource_name)

        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))