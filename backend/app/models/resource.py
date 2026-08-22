from sqlalchemy import Column, Integer, String, JSON
from app.database import Base

class Resource(Base):
    __tablename__ = 'resources'

    id = Column(Integer, primary_key=True, index=True)
    provider = Column(String, index=True)
    resource_type = Column(String, index=True)
    resource_name = Column(String, index=True)
    configuration = Column(JSON, nullable=True)

    def __repr__(self):
        return f"<Resource(provider={self.provider}, resource_type={self.resource_type}, resource_name={self.resource_name})>"