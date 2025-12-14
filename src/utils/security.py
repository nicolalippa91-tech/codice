import hashlib
import os
import base64
from hmac import compare_digest

# Algoritmo PBKDF2-HMAC-SHA256 (standard)
def hash_password(password: str) -> str:
    # Genero hash sicuro per la password.
    salt = os.urandom(16)
    key = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt,
        100_000
    )
    # Codifica salt + hash in base64
    return base64.b64encode(salt + key).decode('utf-8')


def verify_password(password: str, stored_hash: str) -> bool:
    # Verifica password contro hash salvato.
    try:
        decoded = base64.b64decode(stored_hash.encode('utf-8'))
        salt, key = decoded[:16], decoded[16:]
        new_key = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt,
            100_000
        )
        return compare_digest(key, new_key)
    except Exception:
        return False
