"""Проверка HTTP-сервисов (портал, captcha-страница, личный кабинет)."""


def check_http(url: str, expected_status: int = 200, timeout: float = 5.0) -> "tuple[bool, int]":
    """Возвращает кортеж (успех, фактический код ответа). При сетевой ошибке — (False, 0)."""
    import requests

    try:
        response = requests.get(url, timeout=timeout)
    except requests.RequestException:
        return False, 0
    return response.status_code == expected_status, response.status_code
