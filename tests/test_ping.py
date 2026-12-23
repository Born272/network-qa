import sys

import pytest

from net_checks import ping


def test_ping_command_unix():
    if sys.platform == "win32":
        pytest.skip("Unix-синтаксис ping не проверяется на Windows")
    cmd = ping.build_ping_command("8.8.8.8", count=3, timeout=2)
    assert cmd == ["ping", "-c", "3", "-W", "2", "8.8.8.8"]


def test_ping_command_windows():
    if sys.platform != "win32":
        pytest.skip("Windows-синтаксис ping проверяется только на Windows")
    cmd = ping.build_ping_command("8.8.8.8", count=3, timeout=2)
    assert cmd == ["ping", "-n", "3", "-w", "2000", "8.8.8.8"]
