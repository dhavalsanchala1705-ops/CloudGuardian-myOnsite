from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Violation(BaseModel):
    id: int
    timestamp: datetime
    provider: str
    resource_type: str
    resource_name: str
    rule_name: str
    severity: str
    action: str
    status: str
    triggered_by: str
    before_state: Optional[str] = None
    after_state: Optional[str] = None

class ViolationCreate(BaseModel):
    provider: str
    resource_type: str
    resource_name: str
    rule_name: str
    severity: str
    action: str
    status: str
    triggered_by: str
    before_state: Optional[str] = None
    after_state: Optional[str] = None

class ViolationUpdate(BaseModel):
    status: str
    after_state: Optional[str] = None