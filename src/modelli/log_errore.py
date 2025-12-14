from sqlalchemy import Column, BigInteger, DateTime, String, Text, func
from .base import Base

class LogErrore(Base):
    __tablename__ = "log_errori"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime, nullable=False, server_default=func.now())
    tipo = Column(String(50), nullable=False)
    messaggio = Column(Text, nullable=False)
    dati_originali = Column(Text)

    def __repr__(self) -> str:
        return f"<LogErrore id={self.id} tipo={self.tipo}>"
