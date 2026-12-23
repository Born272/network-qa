"""Проверка разрешения доменных имён."""

import socket


def resolve_hostname(host: str) -> "list[str] | None":
    """Возвращает список IP-адресов для имени или None, если имя не разрешилось."""
    try:
        infos = socket.getaddrinfo(host, None)
    except socket.gaierror:
        return None
    return sorted({info[4][0] for info in infos})
