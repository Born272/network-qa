"""Проверка доступности TCP-порта (например, SSH 22 или HTTPS 443)."""

import socket


def check_tcp_port(host: str, port: int, timeout: float = 3.0) -> bool:
    """Возвращает True, если удалось установить TCP-соединение."""
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False
