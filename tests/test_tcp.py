"""Тесты TCP-проверки портов."""

import socket

import pytest

from net_checks import tcp


def test_port_open(monkeypatch):
    class FakeSocket:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    monkeypatch.setattr(socket, "create_connection", lambda addr, timeout: FakeSocket())
    assert tcp.check_tcp_port("10.0.0.1", 22) is True


def test_port_closed(monkeypatch):
    def refuse(addr, timeout):
        raise OSError("connection refused")

    monkeypatch.setattr(socket, "create_connection", refuse)
    assert tcp.check_tcp_port("10.0.0.1", 22) is False


def test_parametrized_ports(monkeypatch):
    def refuse(addr, timeout):
        raise OSError("connection refused")

    monkeypatch.setattr(socket, "create_connection", refuse)
    for port in (22, 80, 443):
        assert tcp.check_tcp_port("10.0.0.1", port) is False
