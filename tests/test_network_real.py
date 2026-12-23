"""Проверки живой сети.

Эти тесты требуют реального доступа в интернет и по умолчанию пропускаются
(pytest.ini содержит -m "not network"). Запуск локально: pytest -m network.
"""

import pytest

from net_checks import dns, http, ping, tcp

DNS_NAME = "yandex.ru"
HTTP_URL = "https://yandex.ru"


@pytest.mark.network
def test_internet_reachable():
    assert ping.ping_host("8.8.8.8") is True


@pytest.mark.network
def test_dns_resolves():
    assert dns.resolve_hostname(DNS_NAME) is not None


@pytest.mark.network
def test_https_port_open():
    assert tcp.check_tcp_port(DNS_NAME, 443) is True


@pytest.mark.network
def test_portal_responds_200():
    ok, status = http.check_http(HTTP_URL, expected_status=200)
    assert ok, f"ожидали 200, получили {status}"
