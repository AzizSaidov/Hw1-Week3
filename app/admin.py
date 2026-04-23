from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import *


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Bank profile', {'fields': ('phone_number', 'role')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Bank profile', {'fields': ('phone_number', 'role')}),
    )
    list_display = ('id', 'phone_number', 'role', 'is_staff', 'is_superuser', 'is_active')
    list_filter = ('role', 'is_staff', 'is_superuser', 'is_active')
    search_fields = ('phone_number', 'username')
    ordering = ('id',)


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'first_name', 'last_name', 'passport_id', 'balance')
    list_filter = ('balance',)
    search_fields = ('user__phone_number', 'first_name', 'last_name', 'passport_id')
    readonly_fields = ('balance',)


@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ('id', 'card_number', 'account', 'balance')
    search_fields = ('card_number', 'account__user__phone_number', 'account__first_name', 'account__last_name')
    readonly_fields = ('account', 'card_number', 'balance')

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('id', 'type', 'account_1', 'account_2', 'card_1', 'card_2', 'amount', 'created_at')
    list_filter = ('type', 'created_at')
    search_fields = ('account_1__user__phone_number', 'account_2__user__phone_number', 'card_1__card_number', 'card_2__card_number', 'description')
    readonly_fields = ('account_1', 'account_2', 'card_1', 'card_2', 'amount', 'type', 'description', 'current_balance_account_1', 'current_balance_account_2', 'created_at')

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Deposit)
class DepositAdmin(admin.ModelAdmin):
    list_display = ('id', 'card', 'amount', 'percent')
    search_fields = ('card__card_number', 'card__account__user__phone_number')
    readonly_fields = ('card', 'amount', 'percent')

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Credit)
class CreditAdmin(admin.ModelAdmin):
    list_display = ('id', 'card', 'amount', 'percent')
    search_fields = ('card__card_number', 'card__account__user__phone_number')
    readonly_fields = ('card', 'amount', 'percent')

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
