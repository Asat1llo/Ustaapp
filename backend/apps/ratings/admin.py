from django.contrib import admin
from .models import Rating


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ['task', 'reviewer', 'reviewee', 'score', 'created_at']
    list_filter = ['score', 'created_at']
    search_fields = ['task__title', 'reviewer__phone', 'reviewee__phone']
    readonly_fields = ['created_at']
