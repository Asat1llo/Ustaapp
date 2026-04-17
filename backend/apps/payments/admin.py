from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['task', 'client', 'worker', 'amount', 'status', 'payment_method', 'created_at']
    list_filter = ['status', 'payment_method', 'created_at']
    search_fields = ['task__title', 'client__phone', 'worker__phone', 'transaction_id']
    readonly_fields = ['created_at', 'updated_at']
