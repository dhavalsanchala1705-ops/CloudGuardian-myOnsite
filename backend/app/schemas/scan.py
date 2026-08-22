from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

class ScanRequest(BaseModel):
    target: Optional[str] = "all"
    providers: Optional[List[str]] = ["terraform", "aws", "gcp"]

class ScanResult(BaseModel):
    provider: str
    resource_type: str
    resource_id: str
    violation: str
    severity: str
    details: Optional[Dict[str, Any]] = None

class ScanResponse(BaseModel):
    status: str
    timestamp: datetime = datetime.utcnow()
    results: Dict[str, Any]
