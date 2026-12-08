import pytest
import requests

from odre import client


class FakeSession:
    def __init__(self, response):
        self._response = response
        self.calls = []

    def get(self, url, timeout):
        self.calls.append((url, timeout))
        return self._response


def make_response(status, body=b"", url="https://example.test"):
    r = requests.Response()
    r.status_code = status
    r.reason = "Test"
    r.url = url
    r._content = body
    return r


def test_fetch_bytes_returns_raw_content(monkeypatch):
    fake = FakeSession(make_response(200, b'{"ok": true}'))
    monkeypatch.setattr(client, "_SESSION", fake)

    result = client.fetch_bytes("https://example.test/data")

    assert result == b'{"ok": true}'
    assert fake.calls == [("https://example.test/data", client.REQUEST_TIMEOUT_S)]


def test_fetch_bytes_raises_on_http_error(monkeypatch):
    fake = FakeSession(make_response(404))
    monkeypatch.setattr(client, "_SESSION", fake)

    with pytest.raises(requests.HTTPError):
        client.fetch_bytes("https://example.test/missing")


def test_retry_policy_covers_transient_statuses():
    session = client._build_session()
    retry = session.get_adapter("https://example.test").max_retries

    assert 429 in retry.status_forcelist
    assert 503 in retry.status_forcelist
    assert retry.allowed_methods == ("GET",)
