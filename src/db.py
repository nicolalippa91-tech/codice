from datetime import datetime
import json
import traceback

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from sqlalchemy.exc import SQLAlchemyError

from .config import Config
from .modelli.base import Base
from .modelli.audit import AuditLog
from .modelli.log_errore import LogErrore

engine = create_engine(
    Config.DB_URI,
    pool_pre_ping=True,
    future=True,
)
SessionLocal = scoped_session(sessionmaker(bind=engine, autoflush=False, autocommit=False))

def get_session():
    return SessionLocal()

def write_audit(
    entity_type: str,
    action: str,
    entity_id=None,
    user_cf: str | None = None,
    payload: dict | None = None,
    ip: str | None = None,
    user_agent: str | None = None,
) -> int:
    sess = get_session()
    try:
        rec = AuditLog(
            entity_type=entity_type,
            entity_id=str(entity_id) if entity_id is not None else None,
            action=action,
            user_cf=user_cf,
            payload=json.dumps(payload, ensure_ascii=False) if payload is not None else None,
            ip=ip,
            user_agent=user_agent,
            created_at=datetime.utcnow(),
        )
        sess.add(rec)
        sess.commit()
        return rec.id
    except SQLAlchemyError:
        sess.rollback()
        try:
            err = LogErrore(
                tipo="AUDIT_FAIL",
                messaggio="Eccezione durante write_audit",
                dati_originali=traceback.format_exc()
            )
            sess.add(err)
            sess.commit()
        except Exception:
            sess.rollback()
        raise
    finally:
        sess.close()
