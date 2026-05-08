from django.contrib import admin

from .models import Conversation, Message


class MessageInline(admin.TabularInline):
    model = Message
    extra = 0
    readonly_fields = ('created_at',)


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ('subject', 'client', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('subject', 'client__name')
    inlines = [MessageInline]


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('conversation', 'sender_type', 'read', 'created_at')
    list_filter = ('sender_type', 'read', 'created_at')
