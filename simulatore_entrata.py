import os
import json
import hmac
import hashlib
import requests

API_BASE = os.getenv("API_BASE", "http://127.0.0.1:5501")
URL = f"{API_BASE}/api/v1/webhook/movimento-entrata"
SECRET = os.getenv("WEBHOOK_SECRET", "MarsicaBankSecurity").encode("utf-8")

payload = {
    "iban_destinatario": "IT08C3334E52AA4C78B658DC73D",
    "iban_mittente": "IT11FAKE0000000000000000000",
    "importo": 3000.00,
    "descrizione": "Stipendio",
    "categoria": "stipendio"
}

body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
signature = "sha256=" + hmac.new(SECRET, body, hashlib.sha256).hexdigest()

headers = {
    "Content-Type": "application/json",
    "X-Signature": signature,
}

resp = requests.post(URL, headers=headers, data=body, timeout=10)
print(resp.status_code, resp.text)














