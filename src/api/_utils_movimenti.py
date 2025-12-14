from decimal import Decimal
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select
from ..db import SessionLocal
from ..modelli.conto import Conto
from ..modelli.movimento import Movimento

class MovimentiError(Exception):
    pass

def _as_decimal(x):
    return Decimal(str(x))

def get_conto_locked(session, nConto: str) -> Conto:
# lock conto
    q = select(Conto).where(Conto.nConto == nConto).with_for_update()
    conto = session.execute(q).scalar_one_or_none()
    if not conto:
        raise MovimentiError("Conto non trovato")
    return conto

def crea_movimento(
    session,
    *,
    nConto: str,
    verso: str,                 # entrata o uscita
    categoria: str = "altro",   # bonifico, ricarica ecc..
    importo,
    descrizione: str | None = None,
    canale: str = "INTERNAL",   # SEPA INTERNAL . . . 
    contropartita: str | None = None,  # IBAN esterno o  interno
    stato: str = "CONTABILIZZATO",

) -> Movimento:
    """
    Crea il movimento e aggiorna il saldo nello stesso commit.
    L'importo è sempre positivo, il segno lo determina 'verso'.
    """
    imp = _as_decimal(importo)
    if imp <= 0:
        raise MovimentiError("Importo non valido")


    conto = get_conto_locked(session, nConto)

    mov = Movimento(
        n_conto=nConto,
        verso=verso,
        categoria=categoria,
        importo=imp,
        descrizione=descrizione,
        iban_contropartita=contropartita,
        canale=canale,
        stato=stato,
    )
    session.add(mov)

    # aggiorna saldo
    if verso == "uscita":
        conto.saldo = _as_decimal(conto.saldo) - imp 
    else:  # entrata
        conto.saldo = _as_decimal(conto.saldo) + imp

    return mov

def commit_or_raise(session):
    try:
        session.commit()
    except IntegrityError as e:
        session.rollback()
        raise MovimentiError(f"Errore DB: {e}")
