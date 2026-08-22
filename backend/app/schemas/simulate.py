from pydantic import BaseModel
from typing import Optional, Dict, Any

class SimulateRequest(BaseModel):
    attack_type: str

class SimulateResponse(BaseModel):
    message: str
    result: Dict[str, Any]
    status: str = "success"
