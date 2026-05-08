from django.db import models

from clients.models import Client


class Conversation(models.Model):
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('closed', 'Closed'),
        ('archived', 'Archived'),
    ]

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='conversations')
    subject = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='open')

    def __str__(self):
        return f"{self.subject} - {self.client.name}"

    class Meta:
        ordering = ['-created_at']


class Message(models.Model):
    SENDER_TYPE_CHOICES = [
        ('client', 'Client'),
        ('staff', 'Staff'),
    ]

    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    sender_type = models.CharField(max_length=10, choices=SENDER_TYPE_CHOICES)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.sender_type} message in {self.conversation.subject}"

    class Meta:
        ordering = ['created_at']
