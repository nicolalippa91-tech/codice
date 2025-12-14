# src/modelli/utente.py
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Date
from sqlalchemy.orm import relationship
from .base import Base

class Utente(Base):
    __tablename__ = 'utenti'

    codiceFiscale     = Column(String(16), primary_key=True)
    nome              = Column(String(50), nullable=False)
    cognome           = Column(String(50), nullable=False)
    email             = Column(String(100), nullable=False, unique=True)
    passwordHash      = Column(String(255), nullable=False)
    dataRegistrazione = Column(DateTime, default=datetime.utcnow)
    telefono          = Column(String(20), nullable=True)
    dataNascita       = Column(Date, nullable=True) 
    conti = relationship("Conto", back_populates="proprietario")
