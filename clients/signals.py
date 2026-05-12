from django.conf import settings
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver

from clients.models import IntakeForm
from conversations.models import Message


@receiver(post_save, sender=IntakeForm)
def notify_on_intake_form(sender, instance, created, **kwargs):
    """Send email notification when a new intake form (contact submission) is created."""
    if not created:
        return

    to_email = getattr(settings, 'NOTIFICATION_EMAIL', None)
    if not to_email:
        return

    form_data = instance.form_data or {}
    name = form_data.get('name', 'Unknown')
    email = form_data.get('email', 'N/A')
    service = form_data.get('service', 'N/A')
    message = form_data.get('message', '')

    send_mail(
        subject=f'[Altitudz] New lead from {name}',
        message=(
            f'New contact form submission:\n\n'
            f'Name: {name}\n'
            f'Email: {email}\n'
            f'Service: {service}\n'
            f'Message:\n{message}\n\n'
            f'Status: {instance.status}\n'
            f'View in admin: /admin/clients/intakeform/{instance.pk}/change/'
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[to_email],
        fail_silently=True,
    )


@receiver(post_save, sender=Message)
def notify_on_new_message(sender, instance, created, **kwargs):
    """Send email notification when a new message is created by a client."""
    if not created:
        return

    # Only notify on client messages, not staff replies
    if instance.sender_type != 'client':
        return

    to_email = getattr(settings, 'NOTIFICATION_EMAIL', None)
    if not to_email:
        return

    conversation = instance.conversation
    client_name = conversation.client.name

    send_mail(
        subject=f'[Altitudz] New message from {client_name}',
        message=(
            f'New message in conversation: {conversation.subject}\n\n'
            f'From: {client_name}\n'
            f'Message:\n{instance.content}\n\n'
            f'View in admin: /admin/conversations/conversation/{conversation.pk}/change/'
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[to_email],
        fail_silently=True,
    )
