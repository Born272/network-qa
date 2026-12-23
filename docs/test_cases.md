# Чек-лист тест-кейсов

| ID | Название | Шаги | Ожидаемый результат | Статус |
|----|----------|------|---------------------|--------|
| TC-01 | ICMP-проверка хоста | Выполнить ping до 8.8.8.8, count=2 | returncode = 0, тест зелёный | Pass |
| TC-02 | Ping недоступного хоста | Выполнить ping до 192.0.2.1 (TEST-NET) | returncode != 0, ping_host = False | Pass |
| TC-03 | Формирование команды ping в Windows | platform.system() = Windows | команда с ключами -n и -w | Pass |
| TC-04 | TCP-порт открыт | Соединение с 10.0.0.1:22 (мок) | check_tcp_port = True | Pass |
| TC-05 | TCP-порт закрыт | Соединение с 10.0.0.1:22, отказ (мок) | check_tcp_port = False, исключение не пробрасывается | Pass |
| TC-06 | DNS-резолвинг | resolve_hostname("example.com") (мок) | список IP, дубликаты удалены | Pass |
| TC-07 | DNS NXDOMAIN | Несуществующее имя (мок) | None, исключение не пробрасывается | Pass |
| TC-08 | HTTP 200 | check_http с моком requests | (True, 200) | Pass |
| TC-09 | HTTP редирект | Ответ 302 при ожидании 200 | (False, 302) | Pass |
| TC-10 | Парсер hostname | Конфиг с "hostname R1-TST" | R1-TST | Pass |
| TC-11 | Парсер интерфейсов | Конфиг с 2 интерфейсами | ip, маска, статус shutdown | Pass |
| TC-12 | Парсер VLAN | VLAN 10 активен, VLAN 20 shutdown | enabled только 10 | Pass |
| TC-13 | Проверка telnet | transport input telnet в конфиге | telnet_enabled = True | Pass |
| TC-14 | Парсер show ip int brief | Вывод с 3 интерфейсами | 3 строки, заголовок пропущен | Pass |
| TC-15 | Парсер show version | Вывод с версией и uptime | version и uptime извлечены | Pass |
| TC-16 | Мок устройства, запись команд | 2 команды подряд | commands сохранены в порядке отправки | Pass |
| TC-17 | Мок устройства, неизвестная команда | show running-config | пустая строка | Pass |
