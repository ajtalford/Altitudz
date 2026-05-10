from datetime import date, timedelta

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone

from clients.models import Client, IntakeForm
from conversations.models import Conversation, Message
from payments.models import Invoice, Subscription


class Command(BaseCommand):
    help = 'Create demo user and sample data for showcasing the platform'

    def handle(self, *args, **options):
        # Create demo user
        user, created = User.objects.get_or_create(
            username='demo',
            defaults={
                'email': 'demo@altitudz.dev',
                'first_name': 'Demo',
                'last_name': 'Client',
            },
        )
        if created:
            user.set_password('demo1234')
            user.save()
            self.stdout.write(self.style.SUCCESS('Created demo user (demo / demo1234)'))
        else:
            self.stdout.write('Demo user already exists')

        # Create client
        client, _ = Client.objects.get_or_create(
            email='demo@altitudz.dev',
            defaults={
                'name': 'Demo Client',
                'phone': '+1234567890',
                'company': 'Demo Corp',
                'status': 'active',
            },
        )

        # Conversations
        conversations_data = [
            ('AI Agent Platform - Kickoff', 'open', [
                ('client', 'Hi, we want to discuss the agent platform project timeline.'),
                ('staff', 'Great! We can start next week. Let me share the initial architecture doc.'),
                ('client', 'Perfect. Can we also scope the RAG component?'),
                ('staff', 'Absolutely. I\'ll prepare a proposal for the RAG pipeline by Friday.'),
            ]),
            ('Security Audit Request', 'open', [
                ('client', 'We need a penetration test on our API gateway before launch.'),
                ('staff', 'We can schedule that for next week. I\'ll send over the engagement letter.'),
            ]),
            ('Data Pipeline Review', 'open', [
                ('client', 'Starting Data Pipeline Review'),
                ('staff', 'Great, let us review the scope for Data Pipeline Review.'),
            ]),
            ('CI/CD Setup', 'open', [
                ('client', 'Starting CI/CD Setup'),
                ('staff', 'Great, let us review the scope for CI/CD Setup.'),
            ]),
            ('Onboarding Complete', 'closed', [
                ('staff', 'Welcome aboard! Everything is set up. You can access all services through this dashboard.'),
            ]),
        ]

        for subject, status, msgs in conversations_data:
            convo, created = Conversation.objects.get_or_create(
                client=client, subject=subject,
                defaults={'status': status},
            )
            if created:
                for sender, content in msgs:
                    Message.objects.create(
                        conversation=convo, sender_type=sender, content=content,
                    )

        # Invoices
        invoices_data = [
            (5000, 'paid', 150),
            (8000, 'paid', 120),
            (3500, 'paid', 90),
            (6000, 'paid', 60),
            (4500, 'paid', 30),
            (12500, 'sent', -15),
            (3000, 'draft', -30),
        ]

        for amount, status, days_ago in invoices_data:
            Invoice.objects.get_or_create(
                client=client, amount=amount, status=status,
                defaults={'due_date': date.today() - timedelta(days=days_ago)},
            )

        # Subscription
        Subscription.objects.get_or_create(
            client=client, plan_name='Pro Plan',
            defaults={
                'status': 'active',
                'current_period_end': timezone.now() + timedelta(days=25),
            },
        )

        # Intake form
        IntakeForm.objects.get_or_create(
            client=client, status='approved',
            defaults={'form_data': {
                'service': 'ai',
                'message': 'Need autonomous agent platform for customer support',
            }},
        )

        self.stdout.write(self.style.SUCCESS('Demo data setup complete!'))
        self.stdout.write(f'  Login: demo / demo1234')
        self.stdout.write(f'  Conversations: {Conversation.objects.filter(client=client).count()}')
        self.stdout.write(f'  Invoices: {Invoice.objects.filter(client=client).count()}')
