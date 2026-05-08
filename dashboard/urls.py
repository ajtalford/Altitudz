from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.index, name='index'),
    path('conversations/', views.conversations, name='conversations'),
    path('conversations/new/', views.new_conversation, name='new_conversation'),
    path('conversations/<int:pk>/', views.conversation_detail, name='conversation_detail'),
    path('invoices/', views.invoices, name='invoices'),
    path('profile/', views.profile, name='profile'),
]
