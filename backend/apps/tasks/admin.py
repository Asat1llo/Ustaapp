from django.contrib import admin
from .models import Task, TaskImage


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'client', 'category', 'difficulty', 'status', 'price_min', 'price_max', 'created_at']
    list_filter = ['status', 'difficulty', 'category', 'created_at']
    search_fields = ['title', 'description', 'client__phone']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(TaskImage)
class TaskImageAdmin(admin.ModelAdmin):
    list_display = ['task', 'type', 'uploaded_by', 'uploaded_at']
    list_filter = ['type', 'uploaded_at']
    search_fields = ['task__title']
