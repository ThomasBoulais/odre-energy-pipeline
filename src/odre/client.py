import requests
from odre.config import REQUEST_TIMEOUT_S

_session = requests.Session()

def fetch_json(url: str) -> list[dict]:
    response = _session.get(url, timeout=REQUEST_TIMEOUT_S)
    response.raise_for_status()  # raises on 4xx/5xx instead of saving an error page
    return response.json()

def fetch_bytes(url: str) -> list[dict]:
    response = _session.get(url, timeout=REQUEST_TIMEOUT_S)
    response.raise_for_status()  # raises on 4xx/5xx instead of saving an error page
    return response.content