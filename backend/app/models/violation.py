from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.database import Base

class Violation(Base):
    __tablename__ = 'violations'

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    provider = Column(String, index=True)
    resource_type = Column(String, index=True)
    resource_name = Column(String, index=True)
    rule_name = Column(String, index=True)
    severity = Column(String)
    action = Column(String, nullable=True, default="remediate")
    status = Column(String, default="detected")
    triggered_by = Column(String, default="scanner")
    before_state = Column(String, nullable=True)
    after_state = Column(String, nullable=True)