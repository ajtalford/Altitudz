from datetime import date, timedelta
from django.test import TestCase
from clients.models import Client
from .models import Invoice, Subscription


class InvoiceModelTest(TestCase):
    def setUp(self):
        self.client_obj = Client.objects.create(name="Test", email="t@t.com")
        self.invoice = Invoice.objects.create(
            client=self.client_obj, amount=5000.00,
            status="sent", due_date=date.today() + timedelta(days=30),
        )

    def test_invoice_creation(self):
        self.assertEqual(self.invoice.amount, 5000.00)
        self.assertEqual(self.invoice.status, "sent")

    def test_invoice_str(self):
        self.assertIn("Test", str(self.invoice))
        self.assertIn("5000", str(self.invoice))

    def test_invoice_default_status(self):
        inv = Invoice.objects.create(
            client=self.client_obj, amount=100, due_date=date.today(),
        )
        self.assertEqual(inv.status, "draft")

    def test_invoice_cascade_delete(self):
        self.client_obj.delete()
        self.assertEqual(Invoice.objects.count(), 0)


class SubscriptionModelTest(TestCase):
    def setUp(self):
        self.client_obj = Client.objects.create(name="Test", email="t@t.com")
        self.sub = Subscription.objects.create(
            client=self.client_obj, plan_name="Pro", status="active",
        )

    def test_subscription_creation(self):
        self.assertEqual(self.sub.plan_name, "Pro")
        self.assertEqual(self.sub.status, "active")

    def test_subscription_str(self):
        self.assertIn("Test", str(self.sub))
        self.assertIn("Pro", str(self.sub))
