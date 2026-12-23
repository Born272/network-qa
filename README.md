# network-qa — автотесты сетевой инфраструктуры на Python

Портфолио-проект: набор автоматических проверок для сетевой инфраструктуры —
доступность сервисов (ping, TCP, DNS, HTTP) и тесты конфигураций сетевых
устройств в стиле Cisco IOS.

## Что тестируется

- **Доступность сети:** ICMP ping, TCP-порты (SSH 22, HTTPS 443), DNS-резолвинг, HTTP-ответы.
- **Конфигурации устройств:** разбор running-config — имя хоста, интерфейсы, VLAN,
  баннер, проверка безопасности (открытый telnet).
- **Вывод CLI устройств:** парсинг `show ip interface brief` и `show version`.
- **Мок устройства:** интеграционные тесты через `FakeNetworkDevice` —
  имитация клиента netmiko без реального железа, проверяются и ответы, и отправленные команды.

## Стек

Python 3.8, pytest, requests, netmiko (для реальных устройств), Allure Отчёты Allure можно сгенерировать локально, GitHub Actions.

## Запуск

```bash
pip install -r requirements.txt
pytest                     # офлайн-тесты (моки), сеть не нужна
pytest -m network          # проверки живой сети (интернет обязателен)
```

## Структура

```
network-qa-portfolio/
├── net_checks/            # тестируемая библиотека проверок
│   ├── ping.py            # ICMP-проверка
│   ├── tcp.py             # TCP-порты
│   ├── dns.py             # DNS-резолвинг
│   ├── http.py            # HTTP-статусы
│   ├── config_parser.py   # разбор Cisco-конфигов
│   ├── cli_parser.py      # разбор вывода show-команд
│   └── fake.py            # мок сетевого устройства
├── tests/                 # юнит- и интеграционные тесты (pytest)
├── docs/
│   ├── test_cases.md      # чек-лист тест-кейсов
│   └── bug_report_example.md
└── .github/workflows/     # CI: pytest на каждый push
```

## Отчёты Allure

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## Идеи развития

- Подключить реальное устройство через netmiko (Фикстура с credentials из .env).
- SNMP-проверки (получение ifInOctets, аптайма).
- Нагрузочный сценарий в Locust против веб-портала.
- Отчёт Allure в CI с публикацией на GitHub Pages.
