from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime

class RemediationRequest(BaseModel):
    violation_id: Optional[int] = None
    resource_name: str
    mode: Optional[str] = "simulation"

class RemediationResponse(BaseModel):
    status: str
    message: str
    resource_name: str
    mode: str
    before_state: Optional[str] = None
    after_state: Optional[str] = None
    timestamp: datetime = datetime.utcnow()
