from django.test import TestCase
from clients.models import Client
from .models import Conversation, Message


class ConversationModelTest(TestCase):
    def setUp(self):
        self.client_obj = Client.objects.create(name="Test", email="t@t.com")
        self.convo = Conversation.objects.create(
            client=self.client_obj, subject="Test Subject",
        )

    def test_conversation_creation(self):
        self.assertEqual(self.convo.subject, "Test Subject")
        self.assertEqual(self.convo.status, "open")

    def test_conversation_str(self):
        self.assertIn("Test Subject", str(self.convo))
        self.assertIn("Test", str(self.convo))

    def test_conversation_cascade_delete(self):
        self.client_obj.delete()
        self.assertEqual(Conversation.objects.count(), 0)


class MessageModelTest(TestCase):
    def setUp(self):
        self.client_obj = Client.objects.create(name="Test", email="t@t.com")
        self.convo = Conversation.objects.create(
            client=self.client_obj, subject="Test",
        )
        self.msg = Message.objects.create(
            conversation=self.convo, sender_type="client", content="Hello",
        )

    def test_message_creation(self):
        self.assertEqual(self.msg.content, "Hello")
        self.assertEqual(self.msg.sender_type, "client")
        self.assertFalse(self.msg.read)

    def test_message_str(self):
        self.assertIn("client", str(self.msg))

    def test_message_ordering(self):
        msg2 = Message.objects.create(
            conversation=self.convo, sender_type="staff", content="Hi back",
        )
        msgs = list(self.convo.messages.all())
        self.assertEqual(msgs[0], self.msg)
        self.assertEqual(msgs[1], msg2)

    def test_message_cascade_delete(self):
        self.convo.delete()
        self.assertEqual(Message.objects.count(), 0)
