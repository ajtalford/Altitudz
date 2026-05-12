from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.index, name='index'),
    path('analytics/', views.analytics, name='analytics'),
    path('conversations/', views.conversations, name='conversations'),
    path('conversations/new/', views.new_conversation, name='new_conversation'),
    path('conversations/<int:pk>/', views.conversation_detail, name='conversation_detail'),
    path('invoices/', views.invoices, name='invoices'),
    path('subscriptions/', views.subscriptions, name='subscriptions'),
    path('documents/', views.documents, name='documents'),
    path('referrals/', views.referrals, name='referrals'),
    path('profile/', views.profile, name='profile'),
]
