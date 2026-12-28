from typing import Protocol

class Notifier(Protocol):
    def send(self, recipient: str, message: str) -> None: ...

class EmailNotifier:
    def __init__(self):
        self.sent = []
    def send(self, recipient: str, message: str) -> None:
        self.sent.append((recipient, message))

class SmsNotifier:
    def __init__(self):
        self.sent = []
    def send(self, recipient: str, message: str) -> None:
        self.sent.append((recipient, message))

class NotificationService:
    def __init__(self, channels: list[Notifier]):
        self.channels = channels
    def send(self, recipient: str, message: str) -> None:
        for channel in self.channels:
            channel.send(recipient, message)
