import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from odre.config import REQUEST_TIMEOUT_S


def _build_session() -> requests.Session:
    retry = Retry(
        total=5,
        backoff_factor=1,  # roughly wait time between attempts
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=("GET",),
        respect_retry_after_header=True,
    )
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=retry))
    session.headers.update({"User-Agent": "odre-energy-pipeline/0.1"})
    return session


_SESSION = _build_session()

def fetch_json(url: str) -> list[dict]:
    response = _SESSION.get(url, timeout=REQUEST_TIMEOUT_S)
    response.raise_for_status()  # raises on 4xx/5xx instead of saving an error page
    return response.json()

def fetch_bytes(url: str) -> list[dict]:
    response = _SESSION.get(url, timeout=REQUEST_TIMEOUT_S)
    response.raise_for_status()  # raises on 4xx/5xx instead of saving an error page
    return response.content