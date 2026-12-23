"""Интеграционные тесты: мок устройства + парсеры.

Проверяем одновременно результат парсинга и то, какие команды
реально отправлены на устройство.
"""

from net_checks import cli_parser
from net_checks.fake import FakeNetworkDevice

SHOW_IP_BRIEF = """
Interface              IP-Address      OK? Method Status                Protocol 
GigabitEthernet0/1     10.0.1.1        YES manual up                    up       
GigabitEthernet0/2     192.168.10.1    YES manual administratively down down     
"""

SHOW_VERSION = """
Cisco IOS Software, Version 15.2(4)M7, RELEASE SOFTWARE (fc2)
Router uptime is 3 weeks, 2 days, 11 hours, 5 minutes
"""


def test_device_commands_are_recorded():
    device = FakeNetworkDevice({
        "show ip interface brief": SHOW_IP_BRIEF,
        "show version": SHOW_VERSION,
    })
    device.send_command("show ip interface brief")
    device.send_command("show version")
    assert device.commands == ["show ip interface brief", "show version"]


def test_device_unknown_command_returns_empty():
    device = FakeNetworkDevice({})
    assert device.send_command("show running-config") == ""


def test_device_brief_parsing():
    device = FakeNetworkDevice({"show ip interface brief": SHOW_IP_BRIEF})
    rows = cli_parser.parse_show_ip_int_brief(device.send_command("show ip interface brief"))
    assert rows[0]["protocol"] == "up"
    assert rows[1]["status"] == "administratively down"
