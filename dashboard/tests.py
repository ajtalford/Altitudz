from datetime import date, timedelta
from django.test import TestCase
from django.contrib.auth.models import User
from clients.models import Client
from conversations.models import Conversation, Message
from payments.models import Invoice


class DashboardAuthTest(TestCase):
    def test_dashboard_requires_login(self):
        resp = self.client.get("/dashboard/")
        self.assertEqual(resp.status_code, 302)
        self.assertIn("login", resp.url)

    def test_conversations_requires_login(self):
        resp = self.client.get("/dashboard/conversations/")
        self.assertEqual(resp.status_code, 302)

    def test_invoices_requires_login(self):
        resp = self.client.get("/dashboard/invoices/")
        self.assertEqual(resp.status_code, 302)


class DashboardViewsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("testuser", "test@test.com", "pass1234")
        self.client_obj = Client.objects.create(name="Test", email="test@test.com", status="active")
        self.client.login(username="testuser", password="pass1234")

    def test_dashboard_index(self):
        resp = self.client.get("/dashboard/")
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Welcome back")

    def test_dashboard_conversations_empty(self):
        resp = self.client.get("/dashboard/conversations/")
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "No conversations yet")

    def test_dashboard_invoices_empty(self):
        resp = self.client.get("/dashboard/invoices/")
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "No invoices yet")

    def test_dashboard_profile(self):
        resp = self.client.get("/dashboard/profile/")
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "test@test.com")

    def test_dashboard_stats_count(self):
        Conversation.objects.create(client=self.client_obj, subject="Test", status="open")
        Invoice.objects.create(client=self.client_obj, amount=100, status="sent", due_date=date.today())
        resp = self.client.get("/dashboard/")
        self.assertContains(resp, "1")  # open conversations and pending invoices


class ConversationFlowTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("testuser", "test@test.com", "pass1234")
        self.client_obj = Client.objects.create(name="Test", email="test@test.com")
        self.client.login(username="testuser", password="pass1234")

    def test_create_conversation(self):
        resp = self.client.post("/dashboard/conversations/new/", {
            "subject": "New Project",
            "content": "I need help with AI",
        })
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(Conversation.objects.count(), 1)
        self.assertEqual(Message.objects.count(), 1)
        self.assertEqual(Message.objects.first().content, "I need help with AI")

    def test_reply_to_conversation(self):
        convo = Conversation.objects.create(client=self.client_obj, subject="Test")
        resp = self.client.post(f"/dashboard/conversations/{convo.pk}/", {
            "content": "Follow up message",
        })
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(Message.objects.count(), 1)
        self.assertEqual(Message.objects.first().sender_type, "client")

    def test_view_conversation_marks_staff_messages_read(self):
        convo = Conversation.objects.create(client=self.client_obj, subject="Test")
        msg = Message.objects.create(
            conversation=convo, sender_type="staff", content="Hey", read=False,
        )
        self.client.get(f"/dashboard/conversations/{convo.pk}/")
        msg.refresh_from_db()
        self.assertTrue(msg.read)

    def test_cannot_view_other_clients_conversation(self):
        other = Client.objects.create(name="Other", email="other@test.com")
        convo = Conversation.objects.create(client=other, subject="Private")
        resp = self.client.get(f"/dashboard/conversations/{convo.pk}/")
        self.assertEqual(resp.status_code, 404)
