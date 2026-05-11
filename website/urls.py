from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.home, name='home'),
    path('contact/', views.contact, name='contact'),
    path('demo/', views.demo_login, name='demo_login'),
    path('chat/', views.chat, name='chat'),
    path('sms/', views.sms_webhook, name='sms_webhook'),
]
