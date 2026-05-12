from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.home, name='home'),
    path('pricing/', views.pricing, name='pricing'),
    path('contact/', views.contact, name='contact'),
    path('subscribe/', views.subscribe, name='subscribe'),
    path('demo/', views.demo_login, name='demo_login'),
    path('chat/', views.chat, name='chat'),
    path('sms/', views.sms_webhook, name='sms_webhook'),
    path('case-studies/', views.case_studies, name='case_studies'),
    path('signup/', views.signup, name='signup'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('sitemap.xml', views.sitemap_xml, name='sitemap_xml'),
]
