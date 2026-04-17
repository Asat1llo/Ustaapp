from django.contrib import admin
from .models import Offer


@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ['task', 'worker', 'price', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['task__title', 'worker__phone']
    readonly_fields = ['created_at', 'updated_at']
