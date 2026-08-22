from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from enum import Enum
from app.database import Base

class AuditStatus(str, Enum):
    SUCCESS = "success"
    FAILED = "failed"
    PENDING = "pending"

class AuditLog(Base):
    __tablename__ = 'audit_logs'

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    provider = Column(String, index=True, default="aws")
    resource_type = Column(String, index=True, default="unknown")
    resource_name = Column(String, index=True, default="unknown")
    rule_name = Column(String, index=True, default="unknown")
    severity = Column(String, default="medium")
    action = Column(String, default="audit")
    status = Column(String, default="success")
    triggered_by = Column(String, default="system")
    before_state = Column(String, nullable=True)
    after_state = Column(String, nullable=True)

# Alias for compatibility with routes importing Audit
Audit = AuditLog