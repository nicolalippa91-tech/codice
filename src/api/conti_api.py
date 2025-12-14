# src/api/conti_api.py
from flask import Blueprint, request, jsonify
from decimal import Decimal, InvalidOperation
from sqlalchemy.exc import IntegrityError
from ..db import SessionLocal
from ..modelli.conto import Conto
from ..modelli.utente import Utente
import uuid

conti_bp = Blueprint("conti", __name__, url_prefix="/api/v1/conti")

TIPI_CONTO_AMMESSI = {"corrente", "risparmio", "deposito"}

def _to_decimal(value, default="0"):
    try:
        return Decimal(str(value if value is not None else default))
    except (InvalidOperation, ValueError):
        raise ValueError("Valore numerico non valido")

def _find_conto_by_id(session, account_id: str):
    c = session.query(Conto).filter_by(nConto=account_id).first()
    if c:
        return c
    return session.query(Conto).filter_by(iban=account_id).first()

def _serialize_conto(c: Conto):
    return {
        "nConto": c.nConto,
        "iban": c.iban,
        "cfProprietario": c.cfProprietario,
        "tipo": c.tipo,
        "saldo": str(c.saldo),
        "dataApertura": c.dataApertura.isoformat() if c.dataApertura else None,
    }

def _genera_iban_unico(session) -> str:
    #genero iban fittizio ma univoco
    while True:
        iban = "IT" + uuid.uuid4().hex[:25].upper()
        if not session.query(Conto).filter_by(iban=iban).first():
            return iban

@conti_bp.get("")
def lista_conti():
    cf = request.args.get("cf")
    if not cf:
        return jsonify({"error": "Parametro 'cf' richiesto"}), 422

    with SessionLocal() as s:
        conti = s.query(Conto).filter_by(cfProprietario=cf).all()
        return jsonify([_serialize_conto(c) for c in conti])

@conti_bp.get("/<account_id>")
def dettaglio_conto(account_id):
    with SessionLocal() as s:
        conto = _find_conto_by_id(s, account_id)
        if not conto:
            return jsonify({"error": "Conto non trovato"}), 404
        return jsonify(_serialize_conto(conto))

@conti_bp.get("/<account_id>/saldo")
def saldo_conto(account_id):
    with SessionLocal() as s:
        conto = _find_conto_by_id(s, account_id)
        if not conto:
            return jsonify({"error": "Conto non trovato"}), 404
        return jsonify({"nConto": conto.nConto, "iban": conto.iban, "saldo": str(conto.saldo)})

# POST /api/v1/conti/
@conti_bp.post("/")
def crea_conto():
    data = request.get_json(silent=True) or {}

    cf = data.get("cf")
    if not cf:
        return jsonify({"error": "Parametro 'cf' richiesto"}), 422

    tipo = (data.get("tipo") or "corrente").lower()
    if tipo not in TIPI_CONTO_AMMESSI:
        return jsonify({"error": f"Tipo conto non valido. Ammessi: {sorted(TIPI_CONTO_AMMESSI)}"}), 422

    saldo_iniziale = Decimal("0")  # sempre zero

    with SessionLocal() as s:
        # verifica utente
        if not s.query(Utente).filter_by(codiceFiscale=cf).first():
            return jsonify({"error": "Utente inesistente"}), 404

        nConto = "ACCT-" + uuid.uuid4().hex[:12].upper()

        # IBAN generato dal sistema 
        iban = _genera_iban_unico(s)

        c = Conto(
            nConto=nConto,
            iban=iban,
            cfProprietario=cf,
            saldo=saldo_iniziale,
            tipo=tipo,
        )
        s.add(c)

        try:
            s.commit()
        except IntegrityError:
            s.rollback()
            return jsonify({"error": "Impossibile creare il conto (duplicato identificativi)"}), 409

        return jsonify(_serialize_conto(c)), 201
