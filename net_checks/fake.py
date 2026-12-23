"""Мок сетевого устройства для тестов без реального оборудования.

Имитирует поведение клиента netmiko: send_command возвращает заранее
заданные ответы и запоминает все отправленные команды — это позволяет
проверять и результат парсинга, и какие команды отправил код.
"""


class FakeNetworkDevice:
    def __init__(self, outputs: dict):
        self.outputs = outputs
        self.commands = []

    def send_command(self, command: str) -> str:
        self.commands.append(command)
        return self.outputs.get(command, "")
