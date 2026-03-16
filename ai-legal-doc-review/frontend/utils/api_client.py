"""
frontend/utils/api_client.py
HTTP client for communicating with the Flask REST API
"""
import os
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from typing import Dict, Any, BinaryIO

API_BASE = os.getenv("API_BASE_URL", "http://localhost:5000")
API_V1 = f"{API_BASE}/api/v1"
TIMEOUT = 300  # 5 minutes — LLM calls can be slow


def _get_session() -> requests.Session:
    """Create a session with retry logic."""
    session = requests.Session()
    retry = Retry(
        total=3,
        backoff_factor=2,
        status_forcelist=[500, 502, 503, 504],
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session


def _handle(response: requests.Response) -> Dict[str, Any]:
    try:
        data = response.json()
    except Exception:
        data = {"message": response.text}
    if not response.ok:
        msg = data.get("message", "Unknown API error")
        raise APIError(msg, response.status_code)
    return data


class APIError(Exception):
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class LegalDocAPI:
    """Thin wrapper around the Flask Legal Document Review API."""

    # ── Health ────────────────────────────────────────────────────────────

    @staticmethod
    def health() -> Dict:
        r = _get_session().get(f"{API_V1}/health/", timeout=10)
        return _handle(r)

    # ── Documents ─────────────────────────────────────────────────────────

    @staticmethod
    def upload_document(file: BinaryIO, filename: str) -> Dict:
        r = _get_session().post(
            f"{API_V1}/documents/upload",
            files={"file": (filename, file)},
            timeout=TIMEOUT,
        )
        return _handle(r)

    @staticmethod
    def list_documents() -> Dict:
        r = _get_session().get(f"{API_V1}/documents/", timeout=30)
        return _handle(r)

    @staticmethod
    def get_document(doc_id: str) -> Dict:
        r = _get_session().get(f"{API_V1}/documents/{doc_id}", timeout=30)
        return _handle(r)

    @staticmethod
    def delete_document(doc_id: str) -> Dict:
        r = _get_session().delete(f"{API_V1}/documents/{doc_id}", timeout=30)
        return _handle(r)

    # ── Review ────────────────────────────────────────────────────────────

    @staticmethod
    def summarise(doc_id: str) -> Dict:
        r = _get_session().get(f"{API_V1}/review/summarise/{doc_id}", timeout=TIMEOUT)
        return _handle(r)

    @staticmethod
    def analyse_risks(doc_id: str) -> Dict:
        r = _get_session().get(f"{API_V1}/review/risks/{doc_id}", timeout=TIMEOUT)
        return _handle(r)

    @staticmethod
    def extract_clauses(doc_id: str) -> Dict:
        r = _get_session().get(f"{API_V1}/review/clauses/{doc_id}", timeout=TIMEOUT)
        return _handle(r)

    @staticmethod
    def extract_obligations(doc_id: str) -> Dict:
        r = _get_session().get(f"{API_V1}/review/obligations/{doc_id}", timeout=TIMEOUT)
        return _handle(r)

    @staticmethod
    def ask_question(doc_id: str, question: str) -> Dict:
        r = _get_session().post(
            f"{API_V1}/review/qa/{doc_id}",
            json={"question": question},
            timeout=TIMEOUT,
        )
        return _handle(r)

    @staticmethod
    def compare_documents(doc_id_a: str, doc_id_b: str) -> Dict:
        r = _get_session().post(
            f"{API_V1}/review/compare",
            json={"doc_id_a": doc_id_a, "doc_id_b": doc_id_b},
            timeout=TIMEOUT,
        )
        return _handle(r)


api = LegalDocAPI()

api = LegalDocAPI()