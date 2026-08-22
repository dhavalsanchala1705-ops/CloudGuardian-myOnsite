from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import get_db

router = APIRouter()

@router.get("/resources", response_model=dict)
def get_resources(db: Session = Depends(get_db)):
    try:
        resource_inventory = {
            "aws": {
                "security_groups": 5,
                "rds": 2,
                "s3": 8
            },
            "gcp": {
                "firewalls": 4,
                "cloudsql": 2
            }
        }
        return resource_inventory
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))