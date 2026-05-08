from django.test import TestCase
from .models import Client, IntakeForm


class ClientModelTest(TestCase):
    def setUp(self):
        self.client_obj = Client.objects.create(
            name="Test User", email="test@example.com",
            phone="+1234567890", company="Test Corp", status="lead",
        )

    def test_client_creation(self):
        self.assertEqual(self.client_obj.name, "Test User")
        self.assertEqual(self.client_obj.email, "test@example.com")
        self.assertEqual(self.client_obj.status, "lead")

    def test_client_str(self):
        self.assertEqual(str(self.client_obj), "Test User")

    def test_client_default_status(self):
        c = Client.objects.create(name="New", email="new@test.com")
        self.assertEqual(c.status, "lead")

    def test_client_email_unique(self):
        with self.assertRaises(Exception):
            Client.objects.create(name="Dupe", email="test@example.com")

    def test_client_ordering(self):
        c2 = Client.objects.create(name="Second", email="second@test.com")
        clients = list(Client.objects.all())
        self.assertEqual(clients[0], c2)


class IntakeFormModelTest(TestCase):
    def setUp(self):
        self.client_obj = Client.objects.create(name="Test", email="t@t.com")
        self.form = IntakeForm.objects.create(
            client=self.client_obj,
            form_data={"service": "ai", "message": "Need help"},
        )

    def test_intake_creation(self):
        self.assertEqual(self.form.form_data["service"], "ai")

    def test_intake_str(self):
        self.assertIn("Test", str(self.form))

    def test_intake_default_status(self):
        self.assertEqual(self.form.status, "pending")

    def test_intake_cascade_delete(self):
        self.client_obj.delete()
        self.assertEqual(IntakeForm.objects.count(), 0)
