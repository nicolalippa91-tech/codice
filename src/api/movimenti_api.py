from flask import Blueprint, request, jsonify, send_file
from decimal import Decimal, InvalidOperation
from io import StringIO
from datetime import datetime
from ..db import get_session, write_audit
from ._security import require_hmac_signature
from ..modelli.conto import Conto
from ..modelli.movimento import Movimento

movimenti_bp = Blueprint("movimenti", __name__)
webhook_bp = Blueprint("webhook", __name__, url_prefix="/api/v1/webhook")

# utility
def _as_decimal(val):
    if isinstance(val, Decimal):
        return val
    try:
        return Decimal(str(val))
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError("Importo non valido")

def _ts(m):

    ts = getattr(m, "created_at", None) or getattr(m, "data_ora", None)
    try:
        return ts.isoformat() if ts else None
    except Exception:
        return None

VALID_CATEGORIE = {"bonifico","ricarica_tel","giroconto","prelievo","versamento","altro"}

# Lista movimenti
@movimenti_bp.get("/")
def lista_movimenti():

    sess = get_session()
    try:
        nConto = request.args.get("nConto")
        iban = request.args.get("iban")


        if not nConto:
            if iban:
                conto = sess.query(Conto).filter(Conto.iban == iban).one_or_none()
                if not conto:
                    return jsonify({"ok": False, "error": "IBAN inesistente"}), 404
                nConto = conto.nConto
            else:
                return jsonify({"ok": False, "error": "Parametro nConto o iban mancante"}), 400

        try:
            limit = int(request.args.get("limit", 50))
            offset = int(request.args.get("offset", 0))
        except ValueError:
            return jsonify({"ok": False, "error": "Parametri limit/offset non validi"}), 400

        q = (sess.query(Movimento)
                .filter(Movimento.nConto == nConto)
                .order_by(Movimento.id.desc()))
        total = q.count()
        rows = q.offset(offset).limit(limit).all()

        items = []
        for m in rows:
            items.append({
                "id": m.id,
                "nConto": m.nConto,
                "verso": m.verso,
                "categoria": m.categoria,
                "importo": float(m.importo),
                "descrizione": m.descrizione,
                "contropartita": getattr(m, "contropartita", None),
                "iban_contropartita": getattr(m, "iban_contropartita", None),
                "canale": m.canale,
                "stato": m.stato,
                "created_at": _ts(m),
            })

        
        return jsonify({"ok": True, "total": total, "items": items, "movimenti": items})
    except Exception as e:
        sess.rollback()
        return jsonify({"ok": False, "error": str(e)}), 500
    finally:
        sess.close()

# Bonifico
@movimenti_bp.post("/bonifico")
def bonifico():
    data = request.get_json(force=True, silent=False)

    importo_raw = data.get("importo")
    n_src = data.get("nConto_sorgente")
    iban_dst = (data.get("iban_destinatario") or "").strip()
    descr = (data.get("descrizione") or data.get("causale") or "Bonifico").strip()

    if not n_src or not iban_dst or importo_raw is None:
        return jsonify({"ok": False, "error": "Parametri mancanti: nConto_sorgente, iban_destinatario, importo"}), 400

    sess = get_session()
    mov_out_id = None
    nuovo_saldo = None
    is_interno = False
    commissione = Decimal("0.00")
    now = datetime.utcnow()

    try:
        importo = _as_decimal(importo_raw)
        if importo <= 0:
            return jsonify({"ok": False, "error": "Importo deve essere > 0"}), 400

        sorgente = (
            sess.query(Conto)
            .filter(Conto.nConto == n_src)
            .one_or_none()
        )
        if not sorgente:
            return jsonify({"ok": False, "error": "Conto sorgente inesistente"}), 404

        if sorgente.saldo is None:
            sorgente.saldo = Decimal("0.00")

        # IBAN interno o esterno?
        conto_dest = sess.query(Conto).filter(Conto.iban == iban_dst).one_or_none()
        is_interno = conto_dest is not None

        COMM_ESTERNO = Decimal("2.00")
        commissione = Decimal("0.00") if is_interno else COMM_ESTERNO
        
        #controllo che il saldo sia sufficiente

        totale_uscita = importo + commissione
        if sorgente.saldo < totale_uscita:
            return jsonify({"ok": False, "error": "Saldo insufficiente"}), 400

        # creazione Movimento in uscita  Bonifico
        mov_out = Movimento(
            nConto=sorgente.nConto,
            data_ora=now,
            verso="uscita",
            categoria="bonifico",
            importo=importo,
            descrizione=descr,
            contropartita=(conto_dest.nConto if is_interno else "ESTERNO"),
            iban_contropartita=(conto_dest.iban if is_interno else iban_dst),
            canale=("INTERNAL" if is_interno else "SEPA"),
            stato="CONTABILIZZATO",
        )
        sess.add(mov_out)
        sorgente.saldo = sorgente.saldo - importo

        if is_interno:
            # creazione movimento in entrata conto interno   Bonifico
            mov_in = Movimento(
                nConto=conto_dest.nConto,
                data_ora=now,
                verso="entrata",
                categoria="bonifico",
                importo=importo,
                descrizione=descr,
                contropartita=sorgente.nConto,
                iban_contropartita=sorgente.iban,
                canale="INTERNAL",
                stato="CONTABILIZZATO",
            )
            sess.add(mov_in)
            conto_dest.saldo = (conto_dest.saldo or Decimal("0.00")) + importo
        else:
            # movimento commissione
            if commissione > 0:
                mov_fee = Movimento(
                    nConto=sorgente.nConto,
                    data_ora=now,
                    verso="uscita",
                    categoria="altro",  
                    importo=commissione,
                    descrizione="Commissione bonifico esterno",
                    contropartita="COMMISSIONI",
                    canale="INTERNAL",
                    stato="CONTABILIZZATO",
                )
                sess.add(mov_fee)
                sorgente.saldo = sorgente.saldo - commissione

        # assegna ID e recupera il saldo Aggiornato
        sess.flush()
        mov_out_id = mov_out.id
        nuovo_saldo = sorgente.saldo

        sess.commit()

    except Exception as e:
        sess.rollback()
        print("ERRORE BONIFICO:", e)
        return jsonify({"ok": False, "error": str(e)}), 400
    finally:
        sess.close()

    try:
        write_audit(
            entity_type="movimento",
            action="CREATE_BONIFICO",
            entity_id=mov_out_id,
            payload={
                "nConto_sorgente": n_src,
                "iban_destinatario": iban_dst,
                "interno": is_interno,
                "importo": str(importo),
                "commissione": str(commissione),
                "timestamp": now.isoformat(),
            },
        )
    except Exception as e:
        print("ERRORE AUDIT BONIFICO:", e)
    
    #JSON da restituire al frontend
    return jsonify({
        "ok": True,
        "movimento_id": mov_out_id,
        "nuovo_saldo": float(nuovo_saldo) if nuovo_saldo is not None else None,
        "commissione": float(commissione),
        "interno": is_interno
    }), 201


#  Ricarica telefonica
@movimenti_bp.post("/ricarica")
def ricarica():

    data = request.get_json(silent=True) or {}

    # campi obbligatori
    required = ["nConto", "numero", "importo", "descrizione"]
    missing = [k for k in required if k not in data]
    if missing:
        return jsonify(
            {"ok": False, "error": f"Missing fields: {', '.join(missing)}"}
        ), 400

    n_conto = data["nConto"]
    numero = (data["numero"] or "").strip()
    descrizione = (data["descrizione"] or "").strip()

    try:
        importo = Decimal(str(data["importo"]).replace(",", "."))
    except Exception:
        return jsonify({"ok": False, "error": "Importo non valido"}), 400

    if importo <= 0:
        return jsonify(
            {"ok": False, "error": "L'importo deve essere maggiore di zero"}
        ), 400

    # logica principale 
    session = get_session()
    try:
        conto = (
            session.query(Conto)
            .filter(Conto.nConto == n_conto)
            .with_for_update()
            .first()
        )
        if not conto:
            session.close()
            return jsonify({"ok": False, "error": "Conto non trovato"}), 404

        if conto.saldo < importo:
            session.close()
            return jsonify({"ok": False, "error": "Saldo insufficiente"}), 400

        # aggiorno saldo
        conto.saldo -= importo

        # creo movimento in uscita per ricarica telefonica
        mov = Movimento(
            nConto=conto.nConto,
            verso="uscita",
            categoria="ricarica_tel",
            descrizione=descrizione,
            importo=importo,
            contropartita=numero,        
            iban_contropartita="",       
            canale="POS",
            stato="CONTABILIZZATO",
        )

        session.add(mov)

        session.commit()
        session.close()

        
        return jsonify({"ok": True})
    except Exception as e:
        session.rollback()
        session.close()
        # log minimale su console per debug
        print("Errore nella ricarica telefonica:", e)
        return jsonify(
            {"ok": False, "error": "Errore interno durante la ricarica"}
        ), 500


#  Webhook movimento in entrata
@webhook_bp.post("/movimento-entrata")
@require_hmac_signature
def movimento_entrata():
    sess = get_session()
    try:
        data = request.get_json(force=True, silent=False)
        required = ["iban_destinatario", "importo", "descrizione", "categoria"]
        missing = [k for k in required if k not in data]
        if missing:
            return jsonify({"ok": False, "error": f"Missing fields: {', '.join(missing)}"}), 400

        iban = data["iban_destinatario"].strip()
        descrizione = data["descrizione"].strip()

        importo = _as_decimal(data["importo"])
        if importo <= 0:
            return jsonify({"ok": False, "error": "Importo deve essere > 0"}), 400

        # mappa categoria input     enum DB
        cat_input = (data.get("categoria") or "").strip().lower()
        cat_map = {
            "bonifico": "bonifico",
            "ricarica_tel": "ricarica_tel",
            "giroconto": "giroconto",
            "prelievo": "prelievo",
            "versamento": "versamento",
            "altro": "altro",
            "entrata": "altro",
            "stipendio": "bonifico"
        }
        categoria_db = cat_map.get(cat_input, "altro")
        assert categoria_db in VALID_CATEGORIE

        conto = sess.query(Conto).filter(Conto.iban == iban).one_or_none()
        if conto is None:
            return jsonify({"ok": False, "error": "IBAN destinatario inesistente"}), 404

        # crea movimento
        mov = Movimento(
            nConto=conto.nConto,
            verso="entrata",
            categoria=categoria_db,
            importo=importo,
            descrizione=descrizione,
            contropartita=data.get("iban_mittente") or "ESTERNO",
            iban_contropartita=data.get("iban_mittente"),
            canale="WEBHOOK",
            stato="CONTABILIZZATO",
        )
        sess.add(mov)

        # aggiorna saldo
        conto.saldo = (conto.saldo or Decimal("0.00")) + importo

        #  Flush prima del commit
        sess.flush()
        mov_id = mov.id
        nuovo_saldo = float(conto.saldo)

        sess.commit()

    except Exception as e:
        sess.rollback()
        return jsonify({"ok": False, "error": str(e)}), 400
    finally:
        sess.close()

    # test audit fuori dalla sessione Orm
    try:
        write_audit(
            entity_type="movimento",
            action="WEBHOOK_IN",
            entity_id=mov_id,
            payload={
                "iban_destinatario": iban,
                "iban_mittente": data.get("iban_mittente"),
                "importo": str(importo),
                "categoria": categoria_db,
                "descrizione": descrizione,
            },
            ip=request.remote_addr,
            user_agent=request.headers.get("User-Agent"),
        )
    except Exception as e:
        print("ERRORE AUDIT WEBHOOK:", e)

    return jsonify({
        "ok": True,
        "movimento_id": mov_id,
        "nuovo_saldo": nuovo_saldo
    }), 200
