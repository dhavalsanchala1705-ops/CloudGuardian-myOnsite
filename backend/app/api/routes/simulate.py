from fastapi import APIRouter, HTTPException
from typing import Optional
from pydantic import BaseModel
from app.core.simulation import simulate_attack

router = APIRouter()

class AttackSimulationRequest(BaseModel):
    attack_type: Optional[str] = "public_db"

@router.post("/simulate-attack")
async def simulate_attack_endpoint(payload: Optional[AttackSimulationRequest] = None, attack_type: Optional[str] = None):
    chosen_type = attack_type or (payload.attack_type if payload else "public_db")
    result = await simulate_attack(chosen_type)
    return {"message": "Attack simulation completed", "status": 200, "result": result}