"""Тесты HTTP-проверок с подменой requests."""

import sys
import types

from net_checks import http


class FakeResponse:
    def __init__(self, status_code):
        self.status_code = status_code


def _install_fake_requests(monkeypatch, status_code=200):
    fake = types.ModuleType("requests")
    fake.RequestException = Exception
    fake.get = lambda url, timeout: FakeResponse(status_code)
    monkeypatch.setitem(sys.modules, "requests", fake)
    return fake


def test_http_200(monkeypatch):
    _install_fake_requests(monkeypatch, 200)
    ok, status = http.check_http("https://example.com")
    assert ok is True and status == 200


def test_http_redirect_treated_as_failure(monkeypatch):
    _install_fake_requests(monkeypatch, 302)
    ok, status = http.check_http("https://example.com", expected_status=200)
    assert ok is False and status == 302


def test_http_network_error(monkeypatch):
    fake = types.ModuleType("requests")
    class RequestException(Exception):
        pass
    fake.RequestException = RequestException

    def raise_error(url, timeout):
        raise RequestException("connect timeout")

    fake.get = raise_error
    monkeypatch.setitem(sys.modules, "requests", fake)
    ok, status = http.check_http("https://example.com")
    assert ok is False and status == 0
