from pydantic import BaseModel
from datetime import datetime

class AuditLog(BaseModel):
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
    before_state: str
    after_state: str

class AuditLogCreate(BaseModel):
    provider: str
    resource_type: str
    resource_name: str
    rule_name: str
    severity: str
    action: str
    status: str
    triggered_by: str
    before_state: str
    after_state: str

class AuditLogResponse(AuditLog):
    pass