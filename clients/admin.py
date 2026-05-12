from django.contrib import admin

from .models import Client, IntakeForm, Referral


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'company', 'status', 'referral_code', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'email', 'company', 'referral_code')
    readonly_fields = ('referral_code',)


@admin.register(IntakeForm)
class IntakeFormAdmin(admin.ModelAdmin):
    list_display = ('client', 'status', 'submitted_at')
    list_filter = ('status', 'submitted_at')
    search_fields = ('client__name',)


@admin.register(Referral)
class ReferralAdmin(admin.ModelAdmin):
    list_display = ('referrer', 'referred_email', 'referral_code', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('referrer__name', 'referred_email', 'referral_code')
