"""Разбор вывода show-команд сетевых устройств."""


def parse_show_ip_int_brief(output: str) -> list:
    """Парсит вывод "show ip interface brief" в список словарей.

    Строку заголовка пропускает, остальные разбивает по пробелам.
    Статус вида "administratively down" состоит из двух слов — учитывается.
    """
    rows = []
    for line in output.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        parts = stripped.split()
        if parts[0] == "Interface" or "IP-Address" in stripped:
            continue
        if len(parts) >= 7:
            rows.append({
                "interface": parts[0],
                "ip": parts[1],
                "ok": parts[2],
                "method": parts[3],
                "status": parts[4] + " " + parts[5],
                "protocol": parts[6],
            })
        elif len(parts) >= 6:
            rows.append({
                "interface": parts[0],
                "ip": parts[1],
                "ok": parts[2],
                "method": parts[3],
                "status": parts[4],
                "protocol": parts[5],
            })
    return rows


def parse_show_version(output: str) -> dict:
    """Достаёт из вывода "show version" версию IOS и uptime устройства."""
    import re
    version = None
    uptime = None
    match = re.search(r"Version\s+(\S+)", output)
    if match:
        version = match.group(1)
    match = re.search(r"uptime is (.+)", output)
    if match:
        uptime = match.group(1).strip()
    return {"version": version, "uptime": uptime}
