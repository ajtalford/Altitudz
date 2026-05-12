from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('pay/<int:invoice_id>/', views.create_checkout, name='create_checkout'),
    path('payment/success/', views.payment_success, name='payment_success'),
    path('payment/cancel/', views.payment_cancel, name='payment_cancel'),
    path('webhook/stripe/', views.stripe_webhook, name='stripe_webhook'),
]
