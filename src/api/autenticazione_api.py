from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from ..db import get_session
from ..modelli.utente import Utente

auth_bp = Blueprint("auth", __name__, url_prefix="/api/v1/auth")


def _val(d: dict, *keys, default=None):
    for k in keys:
        if k in d and d[k] not in (None, ""):
            return d[k]
    return default


def _json_or_text_error(resp):
    try:
        return jsonify(resp)
    except Exception:
        return jsonify({"error": "Errore sconosciuto"}), 500


@auth_bp.post("/registrazione")
def registrazione():
    data = request.get_json(force=True, silent=True) or {}

    # alias accettati dal frontend
    codiceFiscale  = _val(data, "codiceFiscale", "codice_fiscale", "cf", "CF")
    nome           = _val(data, "nome", "first_name")
    cognome        = _val(data, "cognome", "last_name")
    email          = _val(data, "email", "mail")
    password_plain = _val(data, "password", "pwd", "pass")

    if not all([codiceFiscale, nome, cognome, email, password_plain]):
        return jsonify({"error": "Dati obbligatori mancanti"}), 400

    try:
        with get_session() as s:     
            # Unicità email e CF
            if s.query(Utente).filter_by(email=email).first():
                return jsonify({"error": "Email già registrata"}), 409
            if s.get(Utente, codiceFiscale):
                return jsonify({"error": "Codice Fiscale già registrato"}), 409

            u = Utente(
                codiceFiscale=codiceFiscale,
                nome=nome,
                cognome=cognome,
                email=email,
                passwordHash=generate_password_hash(password_plain),  
            )
            s.add(u)
            s.commit()

        return jsonify({"ok": True, "codiceFiscale": codiceFiscale}), 201

    except SQLAlchemyError as ex:
       
        msg = str(ex.__class__.__name__) + ": " + str(ex)
        return jsonify({"error": "Errore database", "detail": msg}), 500
    except Exception as ex:
        return jsonify({"error": "Errore interno", "detail": str(ex)}), 500


@auth_bp.post("/login")
def login():
    data = request.get_json(force=True, silent=True) or {}

    email          = _val(data, "email", "mail")
    codiceFiscale  = _val(data, "codiceFiscale", "codice_fiscale", "cf", "CF")
    password_plain = _val(data, "password", "pwd", "pass")

    if not password_plain or not email :
        return jsonify({"error": "Credenziali mancanti"}), 400

    try:
        with get_session() as s:
            if email:
                user = s.query(Utente).filter_by(email=email).first()
            else:
                user = s.get(Utente, codiceFiscale)

            if not user or not check_password_hash(user.passwordHash, password_plain):
                return jsonify({"error": "Credenziali non valide"}), 401

            return jsonify({
                "codiceFiscale": user.codiceFiscale,
                "nome": user.nome,
                "cognome": user.cognome,
                "email": user.email
            }), 200

    except SQLAlchemyError as ex:
        msg = str(ex.__class__.__name__) + ": " + str(ex)
        return jsonify({"error": "Errore database", "detail": msg}), 500
    except Exception as ex:
        return jsonify({"error": "Errore interno", "detail": str(ex)}), 500
