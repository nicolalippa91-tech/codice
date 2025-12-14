from sqlalchemy import Column, String, DateTime, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base

class Conto(Base):
    __tablename__ = 'conti'

    nConto         = Column(String(32), primary_key=True)                           # PK stringa
    iban           = Column(String(34), nullable=False, unique=True)
    cfProprietario = Column(String(16), ForeignKey('utenti.codiceFiscale'), nullable=False)
    saldo          = Column(Numeric(12, 2), nullable=False, default=0)
    tipo           = Column(String(20), nullable=False, default='corrente')
    dataApertura   = Column(DateTime, nullable=False, default=datetime.utcnow)

    proprietario   = relationship("Utente", back_populates="conti")
    movimenti      = relationship("Movimento", back_populates="conto", cascade="all, delete-orphan")
