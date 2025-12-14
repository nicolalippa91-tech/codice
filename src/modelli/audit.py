from sqlalchemy import Column, String, DateTime, BigInteger
from sqlalchemy.dialects.mysql import LONGTEXT
from sqlalchemy.sql import func
from .base import Base

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    entity_type = Column(String(50), nullable=False)
    entity_id = Column(String(128))
    action = Column(String(64), nullable=False)
    user_cf = Column(String(16))
    payload = Column(LONGTEXT)
    ip = Column(String(45))
    user_agent = Column(String(255))
    created_at = Column(DateTime, server_default=func.now(), nullable=False)

    def __repr__(self) -> str:
        return f"<AuditLog id={self.id} {self.entity_type}:{self.action}>"
