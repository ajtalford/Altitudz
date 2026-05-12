import json

from django.conf import settings
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from clients.models import Client
from .models import Invoice


def _get_client(user):
    try:
        return Client.objects.get(email=user.email)
    except Client.DoesNotExist:
        return None


@login_required
def create_checkout(request, invoice_id):
    """Create a Stripe Checkout session for an invoice and redirect to Stripe."""
    stripe_key = getattr(settings, 'STRIPE_SECRET_KEY', '')
    if not stripe_key:
        return render(request, 'dashboard/payment_error.html', {
            'nav_context': 'dashboard',
            'message': 'Payments are not configured yet. Please contact support at hello@altitudz.dev.',
        })

    client = _get_client(request.user)
    if not client:
        return redirect('dashboard:invoices')

    invoice = get_object_or_404(Invoice, pk=invoice_id, client=client)

    if invoice.status == 'paid':
        return redirect('dashboard:invoices')

    try:
        import stripe
        stripe.api_key = stripe_key

        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {
                        'name': f'Invoice #{invoice.pk} — Altitudz',
                    },
                    'unit_amount': int(invoice.amount * 100),
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=request.build_absolute_uri('/payments/payment/success/') + f'?invoice_id={invoice.pk}',
            cancel_url=request.build_absolute_uri('/payments/payment/cancel/'),
            metadata={
                'invoice_id': str(invoice.pk),
            },
        )
        return redirect(checkout_session.url)

    except Exception as e:
        return render(request, 'dashboard/payment_error.html', {
            'nav_context': 'dashboard',
            'message': f'Could not create checkout session. Please try again or contact support.',
        })


@login_required
def payment_success(request):
    """Success page after Stripe payment."""
    invoice_id = request.GET.get('invoice_id')
    if invoice_id:
        client = _get_client(request.user)
        if client:
            try:
                invoice = Invoice.objects.get(pk=invoice_id, client=client)
                # Mark as paid (webhook is the authoritative source, but update here for UX)
                if invoice.status != 'paid':
                    invoice.status = 'paid'
                    invoice.save()
            except Invoice.DoesNotExist:
                pass

    return render(request, 'dashboard/payment_success.html', {
        'nav_context': 'dashboard',
    })


@login_required
def payment_cancel(request):
    """Cancel page when user abandons Stripe checkout."""
    return render(request, 'dashboard/payment_cancel.html', {
        'nav_context': 'dashboard',
    })


@csrf_exempt
@require_POST
def stripe_webhook(request):
    """Handle Stripe webhook events."""
    stripe_key = getattr(settings, 'STRIPE_SECRET_KEY', '')
    webhook_secret = getattr(settings, 'STRIPE_WEBHOOK_SECRET', '')

    if not stripe_key or not webhook_secret:
        return HttpResponse(status=400)

    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE', '')

    try:
        import stripe
        stripe.api_key = stripe_key
        event = stripe.Webhook.construct_event(payload, sig_header, webhook_secret)
    except (ValueError, Exception):
        return HttpResponse(status=400)

    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        invoice_id = session.get('metadata', {}).get('invoice_id')
        if invoice_id:
            try:
                invoice = Invoice.objects.get(pk=int(invoice_id))
                invoice.status = 'paid'
                invoice.save()
            except (Invoice.DoesNotExist, ValueError):
                pass

    return HttpResponse(status=200)
