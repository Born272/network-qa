"""Тесты разбора вывода show-команд."""

from net_checks import cli_parser

SHOW_IP_BRIEF = """
Interface              IP-Address      OK? Method Status                Protocol 
GigabitEthernet0/1     10.0.1.1        YES manual up                    up       
GigabitEthernet0/2     192.168.10.1    YES manual administratively down down     
Loopback0               unassigned      YES unset  up                    up       
"""

SHOW_VERSION = """
Cisco IOS Software, Version 15.2(4)M7, RELEASE SOFTWARE (fc2)
Router uptime is 3 weeks, 2 days, 11 hours, 5 minutes
System returned to ROM by power-on
"""


def test_parse_show_ip_int_brief():
    rows = cli_parser.parse_show_ip_int_brief(SHOW_IP_BRIEF)
    assert len(rows) == 3
    assert rows[0]["interface"] == "GigabitEthernet0/1"
    assert rows[0]["ip"] == "10.0.1.1"
    assert rows[0]["status"] == "up"
    assert rows[1]["status"] == "administratively down"
    assert rows[2]["ip"] == "unassigned"


def test_parse_show_ip_int_brief_skips_header():
    rows = cli_parser.parse_show_ip_int_brief(SHOW_IP_BRIEF)
    assert all("Interface" != row["interface"] for row in rows)


def test_parse_show_version():
    info = cli_parser.parse_show_version(SHOW_VERSION)
    assert info["version"] == "15.2(4)M7,"
    assert info["uptime"] == "3 weeks, 2 days, 11 hours, 5 minutes"
