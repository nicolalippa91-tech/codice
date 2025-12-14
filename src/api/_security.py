import hmac
import hashlib
from functools import wraps
from flask import request, abort
from ..config import Config

HEADER = "X-Signature"  # formato: sha256=<hex>

def require_hmac_signature(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        sig = request.headers.get(HEADER, "")
        if not sig.startswith("sha256="):
            abort(401, description="Firma mancante o non valida")
        received = sig.split("=", 1)[1].strip()
        body = request.get_data()
        secret = Config.WEBHOOK_SECRET.encode("utf-8")
        expected = hmac.new(secret, body, hashlib.sha256).hexdigest()
        if not hmac.compare_digest(received, expected):
            abort(401, description="Firma errata")
        return func(*args, **kwargs)
    return wrapper
