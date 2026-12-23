"""Юнит-тесты парсера конфигураций Cisco IOS."""

import pytest

from net_checks import config_parser

SAMPLE_CONFIG = """
hostname R1-TST
!
banner motd ^C Authorized access only ^C
!
interface GigabitEthernet0/1
 description Uplink to core
 ip address 10.0.1.1 255.255.255.0
 no shutdown
!
interface GigabitEthernet0/2
 description LAN users
 ip address 192.168.10.1 255.255.255.0
 shutdown
!
vlan 10
 name USERS
vlan 20
 name VOICE
 shutdown
!
line vty 0 4
 transport input telnet
 login
!
"""


def test_extract_hostname():
    assert config_parser.extract_hostname(SAMPLE_CONFIG) == "R1-TST"


def test_extract_hostname_missing():
    assert config_parser.extract_hostname("no hostname here") is None


def test_get_interfaces():
    interfaces = config_parser.get_interfaces(SAMPLE_CONFIG)
    assert len(interfaces) == 2
    uplink = interfaces[0]
    assert uplink["name"] == "GigabitEthernet0/1"
    assert uplink["ip"] == "10.0.1.1"
    assert uplink["mask"] == "255.255.255.0"
    assert uplink["shutdown"] is False


def test_interface_shutdown_state():
    interfaces = config_parser.get_interfaces(SAMPLE_CONFIG)
    assert interfaces[1]["shutdown"] is True


def test_vlans_enabled_only():
    vlans = config_parser.get_vlans(SAMPLE_CONFIG)
    enabled = [v["id"] for v in vlans if v["enabled"]]
    assert enabled == [10]


def test_vlan_names():
    vlans = config_parser.get_vlans(SAMPLE_CONFIG)
    names = {v["id"]: v["name"] for v in vlans}
    assert names[10] == "USERS"


def test_telnet_detected():
    assert config_parser.telnet_enabled(SAMPLE_CONFIG) is True


def test_telnet_disabled_when_ssh_only():
    config = "line vty 0 4\n transport input ssh\n"
    assert config_parser.telnet_enabled(config) is False


def test_telnet_default_when_no_transport_input():
    config = "line vty 0 4\n login\n"
    assert config_parser.telnet_enabled(config) is True


def test_banner():
    assert config_parser.get_banner(SAMPLE_CONFIG) == "Authorized access only"


def test_banner_missing():
    assert config_parser.get_banner("hostname R1") is None
