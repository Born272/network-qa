"""Тесты разрешения DNS-имён."""

import socket

from net_checks import dns


def test_resolve_ok(monkeypatch):
    infos = [(2, 1, 6, "", ("93.184.216.34", 0)), (2, 1, 6, "", ("93.184.216.34", 0))]
    monkeypatch.setattr(socket, "getaddrinfo", lambda host, port: infos)
    assert dns.resolve_hostname("example.com") == ["93.184.216.34"]


def test_resolve_nxdomain(monkeypatch):
    def raise_gaierror(host, port):
        raise socket.gaierror("Name or service not known")

    monkeypatch.setattr(socket, "getaddrinfo", raise_gaierror)
    assert dns.resolve_hostname("nonexistent.invalid") is None
