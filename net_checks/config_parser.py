"""Разбор конфигураций сетевых устройств в стиле Cisco IOS.

Позволяет писать тесты-проверки конфигурации: имя хоста, интерфейсы,
VLAN, опасности вроде открытого telnet и отсутствие баннера.
"""

import re

BANNER_RE = re.compile(r"banner motd \^C(.*?)\^C", re.DOTALL)


def extract_hostname(config: str) -> "str | None":
    """hostname R1 -> R1."""
    match = re.search(r"^hostname\s+(\S+)", config, re.MULTILINE)
    return match.group(1) if match else None


def get_interfaces(config: str) -> list:
    """Возвращает список интерфейсов: имя, ip, маска, shutdown.

    Блок интерфейса заканчивается строкой "!" или началом нового блока.
    """
    interfaces = []
    current = None
    for line in config.splitlines():
        stripped = line.strip()
        iface_match = re.match(r"^interface\s+(\S+)", stripped)
        if iface_match:
            current = {"name": iface_match.group(1), "ip": None, "mask": None, "shutdown": False}
            interfaces.append(current)
            continue
        if current is None:
            continue
        if stripped == "!":
            current = None
            continue
        addr_match = re.match(r"^ip address (\S+) (\S+)$", stripped)
        if addr_match:
            current["ip"], current["mask"] = addr_match.groups()
        elif stripped == "shutdown":
            current["shutdown"] = True
        elif stripped == "no shutdown":
            current["shutdown"] = False
    return interfaces


def get_vlans(config: str) -> list:
    """Возвращает список словарей {id, name, enabled} для всех VLAN из конфига."""
    vlans = []
    current = None
    for line in config.splitlines():
        stripped = line.strip()
        vlan_match = re.match(r"^vlan (\d+)$", stripped)
        if vlan_match:
            current = {"id": int(vlan_match.group(1)), "name": None, "enabled": True}
            vlans.append(current)
            continue
        if current is None:
            continue
        if stripped == "!":
            current = None
            continue
        name_match = re.match(r"^name (\S+)$", stripped)
        if name_match:
            current["name"] = name_match.group(1)
        elif stripped == "shutdown":
            current["enabled"] = False
    return vlans


def telnet_enabled(config: str) -> bool:
    """True, если на vty-линиях разрешён telnet (или transport input не задан —
    в этом случае по умолчанию разрешены и telnet, и ssh)."""
    if re.search(r"transport\s+input\s+\S*telnet", config):
        return True
    if "line vty" in config and "transport input" not in config:
        return True
    return False


def get_banner(config: str) -> "str | None":
    """Возвращает текст banner motd или None, если баннера нет."""
    match = BANNER_RE.search(config)
    return match.group(1).strip() if match else None
