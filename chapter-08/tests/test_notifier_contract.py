import pytest
from app.notifications.base import EmailNotifier, SmsNotifier, NotificationService

@pytest.mark.parametrize("channel_type", [EmailNotifier, SmsNotifier])
def test_channel_meets_contract(channel_type):
    channel = channel_type()
    channel.send("alice", "Hello")
    assert channel.sent == [("alice", "Hello")]

def test_service_sends_to_every_channel():
    email, sms = EmailNotifier(), SmsNotifier()
    service = NotificationService([email, sms])
    service.send("alice", "Hello")
    assert email.sent == sms.sent == [("alice", "Hello")]
