import secrets
import string

from django.db import models


def _generate_code(length=8):
    alphabet = string.ascii_uppercase + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))


class Client(models.Model):
    STATUS_CHOICES = [
        ('lead', 'Lead'),
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    ]

    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    company = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='lead')
    notes = models.TextField(blank=True)
    referral_code = models.CharField(max_length=8, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.referral_code:
            code = _generate_code()
            while Client.objects.filter(referral_code=code).exists():
                code = _generate_code()
            self.referral_code = code
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']


class Referral(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('signed_up', 'Signed Up'),
        ('rewarded', 'Rewarded'),
    ]

    referrer = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='referrals')
    referred_email = models.EmailField()
    referral_code = models.CharField(max_length=8, unique=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.referral_code:
            code = _generate_code()
            while Referral.objects.filter(referral_code=code).exists():
                code = _generate_code()
            self.referral_code = code
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.referrer.name} -> {self.referred_email} ({self.status})"

    class Meta:
        ordering = ['-created_at']


class IntakeForm(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('reviewed', 'Reviewed'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='intake_forms')
    form_data = models.JSONField(default=dict)
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"Intake form for {self.client.name} ({self.status})"

    class Meta:
        ordering = ['-submitted_at']
