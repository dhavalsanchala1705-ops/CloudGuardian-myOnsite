from pydantic import BaseModel
from typing import Optional

class ResourceBase(BaseModel):
    provider: str
    resource_type: str
    resource_name: str
    status: Optional[str] = None

class ResourceCreate(ResourceBase):
    pass

class ResourceUpdate(ResourceBase):
    pass

class Resource(ResourceBase):
    id: int

    class Config:
        orm_mode = True