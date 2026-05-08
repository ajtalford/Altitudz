from django.test import TestCase, Client as TestClient
from clients.models import Client, IntakeForm


class HomePageTest(TestCase):
    def test_home_page_loads(self):
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "ALTITUDZ")
        self.assertContains(resp, "Building Smart Communities")

    def test_home_has_services(self):
        resp = self.client.get("/")
        self.assertContains(resp, "Development")
        self.assertContains(resp, "Artificial Intelligence")
        self.assertContains(resp, "Cyber Security")

    def test_home_has_projects(self):
        resp = self.client.get("/")
        self.assertContains(resp, "Featured Projects")

    def test_home_has_contact_form(self):
        resp = self.client.get("/")
        self.assertContains(resp, 'action="/contact/"')
        self.assertContains(resp, "Send Message")


class ContactFormTest(TestCase):
    def test_contact_post_creates_client_and_intake(self):
        resp = self.client.post("/contact/", {
            "name": "Jane Doe",
            "email": "jane@test.com",
            "service": "ai",
            "message": "I need an AI agent",
        })
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Message sent")
        self.assertEqual(Client.objects.count(), 1)
        self.assertEqual(Client.objects.first().name, "Jane Doe")
        self.assertEqual(IntakeForm.objects.count(), 1)

    def test_contact_get_redirects(self):
        resp = self.client.get("/contact/")
        self.assertEqual(resp.status_code, 302)

    def test_contact_duplicate_email_reuses_client(self):
        Client.objects.create(name="Existing", email="jane@test.com", status="active")
        self.client.post("/contact/", {
            "name": "Jane Doe", "email": "jane@test.com",
            "service": "consulting", "message": "Follow up",
        })
        self.assertEqual(Client.objects.count(), 1)
        self.assertEqual(IntakeForm.objects.count(), 1)


class DemoLoginTest(TestCase):
    def test_demo_login_without_user_redirects_to_login(self):
        resp = self.client.get("/demo/")
        self.assertEqual(resp.status_code, 302)
        self.assertIn("login", resp.url)

    def test_demo_login_with_user(self):
        from django.contrib.auth.models import User
        User.objects.create_user("demo", "demo@test.com", "demo1234")
        resp = self.client.get("/demo/")
        self.assertEqual(resp.status_code, 302)
        self.assertIn("dashboard", resp.url)
