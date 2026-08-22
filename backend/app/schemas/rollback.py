from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class RollbackRequest(BaseModel):
    resource_name: Optional[str] = "main.tf"
    rollback_timestamp: Optional[str] = None

class RollbackResponse(BaseModel):
    message: str
    resource_name: Optional[str] = None
    result: Optional[str] = None
    status: str = "success"
