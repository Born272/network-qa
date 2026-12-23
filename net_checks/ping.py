"""Проверка доступности хоста по ICMP (ping)."""

import platform
import subprocess


def build_ping_command(host: str, count: int, timeout: int) -> list:
    """Собирает команду ping с учётом ОС: Windows использует -n/-w, unix -c/-W."""
    if platform.system().lower() == "windows":
        return ["ping", "-n", str(count), "-w", str(timeout * 1000), host]
    return ["ping", "-c", str(count), "-W", str(timeout), host]


def ping_host(host: str, count: int = 2, timeout: int = 2) -> bool:
    """Возвращает True, если на ping ответили хотя бы раз."""
    cmd = build_ping_command(host, count, timeout)
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout * count + 5)
    return result.returncode == 0
