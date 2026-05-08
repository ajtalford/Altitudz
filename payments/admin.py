from django.contrib import admin

from .models import Invoice, Subscription


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('client', 'amount', 'status', 'due_date', 'created_at')
    list_filter = ('status', 'due_date', 'created_at')
    search_fields = ('client__name', 'stripe_invoice_id')


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('client', 'plan_name', 'status', 'current_period_end')
    list_filter = ('status', 'plan_name')
    search_fields = ('client__name', 'stripe_subscription_id')
