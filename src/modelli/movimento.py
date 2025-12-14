from sqlalchemy import Column, BigInteger, String, DateTime, Enum, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base

class Movimento(Base):
    __tablename__ = 'movimenti'

    id                = Column(BigInteger, primary_key=True, autoincrement=True)
    nConto            = Column(String(32), ForeignKey('conti.nConto'), nullable=False)  
    data_ora          = Column(DateTime, nullable=False, default=datetime.utcnow)
    verso             = Column(Enum('entrata','uscita', name='verso_mov'), nullable=False)
    categoria         = Column(Enum('bonifico','ricarica_tel','giroconto','prelievo','versamento','altro',
                                    name='categoria_mov'), nullable=False, default='altro')
    descrizione       = Column(String(255), default="")
    importo           = Column(Numeric(12,2), nullable=False, default=0)
    contropartita     = Column(String(64), default="")
    iban_contropartita= Column(String(34))
    canale            = Column(Enum('SEPA','POS','ATM','INTERNAL','WEBHOOK', name='canale_mov'),
                               nullable=False, default='INTERNAL')
    stato             = Column(Enum('AUTORIZZATO','CONTABILIZZATO','STORNATO', name='stato_mov'),
                               nullable=False, default='AUTORIZZATO')
    conto = relationship("Conto", back_populates="movimenti")
